import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Any, Dict, List, Optional

import requests
from bs4 import BeautifulSoup

from .config import FetchConfig, ScrapeConfig, SelectorRule
from .utils import read_cache, write_cache


def _fetch_with_retries(url: str, fetch: FetchConfig) -> Dict[str, Any]:
    headers = {"User-Agent": fetch.user_agent, **(fetch.headers or {})}
    last_error: Optional[str] = None

    for attempt in range(fetch.retries + 1):
        try:
            response = requests.get(
                url,
                headers=headers,
                timeout=fetch.timeout,
                verify=fetch.verify_ssl,
            )
            return {
                "status": response.status_code,
                "text": response.text,
                "error": None,
            }
        except requests.RequestException as exc:
            last_error = str(exc)
            if attempt < fetch.retries:
                time.sleep(fetch.backoff * (attempt + 1))
    return {"status": None, "text": "", "error": last_error}


def _extract_fields(html: str, rules: List[SelectorRule]) -> Dict[str, Any]:
    soup = BeautifulSoup(html, "html.parser")
    data: Dict[str, Any] = {}
    for rule in rules:
        element = soup.select_one(rule.selector)
        if not element:
            data[rule.name] = None
            continue
        if rule.attr:
            data[rule.name] = element.get(rule.attr)
        else:
            data[rule.name] = element.get_text(strip=True)
    return data


def process_url(url: str, config: ScrapeConfig) -> Dict[str, Any]:
    cached = read_cache(config.cache_dir, url)
    if cached:
        html = cached
        status = 200
        error = None
    else:
        result = _fetch_with_retries(url, config.fetch)
        html = result["text"]
        status = result["status"]
        error = result["error"]
        if html:
            write_cache(config.cache_dir, url, html)

    payload: Dict[str, Any] = {
        "url": url,
        "status": status,
        "error": error,
    }
    if html:
        payload.update(_extract_fields(html, config.selectors))
    return payload


def run_pipeline(urls: List[str], config: ScrapeConfig) -> List[Dict[str, Any]]:
    results: List[Dict[str, Any]] = []

    with ThreadPoolExecutor(max_workers=config.concurrency) as executor:
        futures = [executor.submit(process_url, url, config) for url in urls]
        for future in as_completed(futures):
            results.append(future.result())
            if config.fetch.delay:
                time.sleep(config.fetch.delay)

    return results
