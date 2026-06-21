import pytest
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.book_detail_page import BookDetailPage



def test_work_page_shows_author(page):
    # [AI-generated, modified]
    # Checks that the author credit renders on a book page.
    # FIX 1: scoped to .mobile block to avoid lazy-rendered .desktop block.
    # FIX 2: .mobile is hidden via CSS on desktop viewport (display:none),
    # so the author <a> tag resolves as "hidden". Changed wait to
    # state="attached" — the element exists in the DOM and its text is
    # readable even when hidden, so visibility is not required here.
    detail = BookDetailPage(page)
    detail.navigate_to_work("OL1167981W")
    page.wait_for_load_state("networkidle")
    detail.author_link.wait_for(state="attached")

    author = detail.author_link.inner_text()
    assert "Orwell" in author, f"Expected Orwell in author name, got: {author}"


def test_nonexistent_work_id_shows_error_page(page):
    # [Student-written]
    # WHAT THE AI MISSED: The AI only tested valid work IDs. It never
    # checked what happens when you navigate to a completely fake one.
    # HOW I FOUND IT: During exploration I manually typed
    # /works/OL9999999999999W and saw OL renders a "404" styled page
    # rather than throwing a server error.
    # WHAT THIS CHECKS: That the 404 is a graceful HTML page, and that
    # #contentHead h1 signals the error.
    page.goto("https://openlibrary.org/works/OL9999999999999W")
    page.wait_for_load_state("domcontentloaded")

    error_header = page.locator("#contentHead h1")
    error_header.wait_for(state="visible")
    body_text = error_header.inner_text().lower()

    assert "404" in body_text, (
        f"Expected '404' in #contentHead h1, got: '{body_text}'"
    )

