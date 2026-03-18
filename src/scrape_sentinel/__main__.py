import argparse
from typing import Any, Dict, List

from .config import FetchConfig, ScrapeConfig, SelectorRule
from .pipeline import run_pipeline
from .utils import load_urls, load_yaml, write_jsonl


def build_config(config_path: str) -> ScrapeConfig:
    raw: Dict[str, Any] = load_yaml(config_path)
    fetch_raw: Dict[str, Any] = raw.get("fetch", {})
    selectors_raw: List[Dict[str, Any]] = raw.get("selectors", [])

    fetch = FetchConfig(
        user_agent=fetch_raw.get("user_agent", "ScrapeSentinel/1.0"),
        timeout=int(fetch_raw.get("timeout", 20)),
        retries=int(fetch_raw.get("retries", 2)),
        backoff=float(fetch_raw.get("backoff", 0.5)),
        delay=float(fetch_raw.get("delay", 0.4)),
        headers=fetch_raw.get("headers", {}),
        verify_ssl=bool(fetch_raw.get("verify_ssl", True)),
    )

    selectors = [
        SelectorRule(
            name=item["name"],
            selector=item["selector"],
            attr=item.get("attr"),
        )
        for item in selectors_raw
    ]

    return ScrapeConfig(
        urls=raw.get("urls", []),
        urls_file=raw.get("urls_file"),
        selectors=selectors,
        concurrency=int(raw.get("concurrency", 4)),
        cache_dir=raw.get("cache_dir", ".cache"),
        output=raw.get("output", "out/results.jsonl"),
        fetch=fetch,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Scrape Sentinel pipeline.")
    parser.add_argument("--config", required=True, help="Path to YAML config file.")
    args = parser.parse_args()

    config = build_config(args.config)
    urls = load_urls(config.urls, config.urls_file)
    if not urls:
        raise SystemExit("No URLs provided. Add urls or urls_file in config.")

    results = run_pipeline(urls, config)
    write_jsonl(config.output, results)

    print(f"Saved {len(results)} results to {config.output}")


if __name__ == "__main__":
    main()
