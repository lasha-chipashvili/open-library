# OpenLibrary Test Suite

Automated Playwright test suite for [openlibrary.org](https://openlibrary.org).  
All tests are **read-only** — no accounts are created, no data is modified.

## Setup

```bash
# 1. Install Python dependencies
pip install pytest playwright pytest-playwright pytest-html

# 2. Install Chromium browser
playwright install chromium

# 3. Run all tests
pytest tests/ -v

# 4. Run with HTML report (for submission)
pytest tests/ -v --html=report.html --self-contained-html
```

## Running tests

```bash
# Run all tests with HTML report
make test
```

The report will be saved as `report.html` in the project root.

## Project structure

```
openlibrary-tests/
├── pages/
│   ├── __init__.py
│   ├── home_page.py          # HomePage POM
│   ├── search_results_page.py  # SearchResultsPage POM
│   ├── book_detail_page.py   # BookDetailPage POM
│   └── author_page.py        # AuthorPage POM
├── tests/
│   ├── test_search.py        # Search functionality
│   ├── test_book_detail.py   # Book / works pages
│   ├── test_author.py        # Author pages
│   └── test_edge_cases.py    # Edge cases (student-written)
├── conftest.py               # Shared fixtures (browser, page)
├── Makefile
└── README.md
```

## Annotation legend

Every test function has one of these annotations in its first comment:

| Annotation | Meaning |
|---|---|
| `[AI-generated]` | Written by AI, verified and confirmed working by student |
| `[AI-generated, modified]` | Written by AI but incorrect; fixed by student |
| `[Student-written]` | Written independently after manual exploration |
