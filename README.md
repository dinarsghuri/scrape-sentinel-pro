# Scrape Sentinel

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/github/license/dinarsghuri/scrape-sentinel-pro)
![Last Commit](https://img.shields.io/github/last-commit/dinarsghuri/scrape-sentinel-pro)

Professional, config-driven web scraping pipeline built for reliability and repeatability.

## Why This Project Stands Out
- Config-first design (no code edits to change targets)
- Built-in retries, backoff, and caching
- Concurrent fetching with clean JSONL output
- Simple, readable architecture ready for real client work

## Quick Start
1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

2. Run the pipeline:

```bash
python -m scrape_sentinel --config configs/example.yaml
```

3. Results are written to `out/results.jsonl`.

## Demo
![Scrape Sentinel Demo](assets/demo.gif)

## Configuration
See `configs/example.yaml` for a full example. Key options:
- `urls` or `urls_file`
- `selectors` (CSS selectors and attributes)
- `concurrency`
- `cache_dir`
- `output`
- `fetch.verify_ssl` (set false in restricted environments)

## Output Format
Each line is a JSON object:
```json
{"url": "https://example.com", "title": "Example Domain", "status": 200}
```

## Sample Output
Screenshot from `samples/sample_results.jsonl`:

![Sample Output](assets/sample.png)

Full sample file:
```json
{"url": "https://httpbin.org/html", "status": 200, "error": null, "title": "Herman Melville - Moby-Dick", "description": null}
{"url": "https://httpbin.org/encoding/utf8", "status": 200, "error": null, "title": "Unicode Demo", "description": null}
```

## Project Structure
```
scrape-sentinel/
  configs/
  data/
  src/
  README.md
```

## Notes
This project is designed to be production-ready and easy to extend:
- Add proxies or rotating user agents
- Expand extraction rules
- Plug in database or cloud storage

## Privacy Notes
- No real credentials or private data are included.
- Local outputs and environment files are ignored via `.gitignore`.
- Sample data uses public endpoints only.
