# QA Interactive Tool

Checks web pages for problems that stop people using them. It includes an offline audit for a folder of HTML, and Playwright scripts that open a page and work through it.

[![Website Check highlighting a problem on a bakery page](https://raw.githubusercontent.com/NOVALENTI/NOVALENTI/main/workbench/img/qa.png)](https://novalenti-workbench.onrender.com/#qa)

**[Try Website Check in your browser](https://novalenti-workbench.onrender.com/#qa)** to find and repair problems in a single page. This repository holds the Python tools.

## Audit a folder of pages

Works offline, with no packages to install.

```bash
python -m src.site_audit path/to/exported-site
```

It finds broken links between pages, links to missing sections, repeated IDs and images without descriptions. It exits with 1 when it finds something, so it can guard a deployment.

## Drive a real browser

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
python main.py --tool links --url https://example.com
```

| Tool | What it does today |
| --- | --- |
| `links` | Lists every link on a page and saves it as JSON. It doesn’t yet request each one. |
| `form` | Fills in a form field. It doesn’t yet confirm a full submission. |
| `journey` | Opens a page and records the steps. The search step is a prototype. |

Run `python main.py` for a menu. Only test sites you own or have permission to test.

## How it fits together

```mermaid
flowchart LR
  A[HTML files] --> B[site_audit] --> D[JSON and exit code]
  C[Live page] --> E[Playwright: links, forms, journey] --> D
```

## Tests

```bash
PYTHONPATH=. pytest tests/test_site_audit.py -q   # offline
PYTHONPATH=. pytest -q                            # needs Chromium and internet access
```

## Next

Request every link and report its status, move browser tests to local pages, and finish the form and search journeys.

## Rights

© 2026 Valentino Herrera. All rights reserved. You may view and fork this repository under GitHub’s terms. For commercial use or adapted versions, email [valentinoherreraofficial@gmail.com](mailto:valentinoherreraofficial@gmail.com).
