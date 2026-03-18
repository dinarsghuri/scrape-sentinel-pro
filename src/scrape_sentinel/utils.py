import hashlib
import json
import os
from typing import Any, Dict, Iterable, List, Optional

import yaml


def load_yaml(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def load_urls(urls: List[str], urls_file: Optional[str]) -> List[str]:
    merged = list(urls)
    if urls_file:
        with open(urls_file, "r", encoding="utf-8") as handle:
            for line in handle:
                value = line.strip()
                if value:
                    merged.append(value)
    return merged


def hash_url(url: str) -> str:
    return hashlib.sha1(url.encode("utf-8")).hexdigest()


def read_cache(cache_dir: str, url: str) -> Optional[str]:
    key = hash_url(url)
    path = os.path.join(cache_dir, f"{key}.html")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as handle:
            return handle.read()
    return None


def write_cache(cache_dir: str, url: str, content: str) -> None:
    ensure_dir(cache_dir)
    key = hash_url(url)
    path = os.path.join(cache_dir, f"{key}.html")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)


def write_jsonl(path: str, rows: Iterable[Dict[str, Any]]) -> None:
    ensure_dir(os.path.dirname(path) or ".")
    with open(path, "w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
