from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class FetchConfig:
    user_agent: str = "ScrapeSentinel/1.0"
    timeout: int = 20
    retries: int = 2
    backoff: float = 0.5
    delay: float = 0.4
    headers: Dict[str, str] = field(default_factory=dict)
    verify_ssl: bool = True


@dataclass
class SelectorRule:
    name: str
    selector: str
    attr: Optional[str] = None


@dataclass
class ScrapeConfig:
    urls: List[str] = field(default_factory=list)
    urls_file: Optional[str] = None
    selectors: List[SelectorRule] = field(default_factory=list)
    concurrency: int = 4
    cache_dir: str = ".cache"
    output: str = "out/results.jsonl"
    fetch: FetchConfig = field(default_factory=FetchConfig)
