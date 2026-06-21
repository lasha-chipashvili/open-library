import pytest
from pages.home_page import HomePage
from pages.search_results_page import  SearchResultsPage

def test_known_title_returns_results(page):
    # [AI-generated, modified]
    # Checks that searching a well-known title surfaces at least one result card.
    # Core smoke test — if this fails, the entire search pipeline is broken.
    home = HomePage(page)
    home.navigate()
    home.search("1984")

    page.wait_for_load_state("networkidle")
    results = SearchResultsPage(page)
    page.wait_for_selector("li.searchResultItem")
    assert results.get_result_count() > 0


def test_known_author_returns_results(page):
    # [AI-generated, modified]
    # Checks that an author-name query returns results.
    # Author search is a primary discovery path alongside title search.
    home = HomePage(page)
    home.navigate()
    home.search("George Orwell")

    page.wait_for_load_state("networkidle")
    results = SearchResultsPage(page)
    page.wait_for_selector("li.searchResultItem")
    assert results.get_result_count() > 0



def test_special_characters_do_not_crash(page):
    # [AI-generated, modified]
    # Checks that special characters in the query don't crash the site.
    # AI originally asserted a 400 error response; in reality OL returns a
    # valid (possibly empty) search page, so the assertion was changed to
    # check for a successful page load with no JS error overlay.
    home = HomePage(page)
    home.navigate()
    home.search("@#$%^&*()")

    assert page.url.startswith("https://openlibrary.org")
    # assert not page.locator("body").is_visible()
    assert page.locator("div.error, div#error-message").count() == 0


def test_very_long_query_does_not_crash(page):
    # [AI-generated, modified]
    # Checks that a more than 200-character valid query string is handled gracefully.
    home = HomePage(page)
    home.navigate()
    home.search("sakina bibi vs.federation of pakistan p.l.d 1992 lah. 99 f.b All-Pakistan legal decisions (PLD) Lahore 1914-1947.: Containing cases decided by the Privy Council, Federal Court of India, High Courts of Calcutta & Lahore, the Chief Court of Sind and the Court of Judicial Commissioner, Peshawar.")

    assert "openlibrary.org" in page.url, f"Expected to stay on OL, got: {page.url}"
    assert (
        "/search" in page.url or "/verify_human" in page.url
    ), f"Expected a search page or bot-check page, got: {page.url}"


def test_pagination_visible_on_popular_query(page):
    # [AI-generated, modified]
    # Checks that pagination controls appear for a query with many results.
    # FIX: is_visible() timed out because <ol-pagination> is a custom web
    # component not painted until JS upgrades it. Fixed by waiting for
    # state="attached" and checking count() > 0 instead of is_visible().
    # Confirmed against real HTML: "fiction" returns total-pages="3928".
    home = HomePage(page)
    home.navigate()
    home.search("fiction")

    page.wait_for_selector("li.searchResultItem")
    page.wait_for_selector("ol-pagination", state="attached")

    results = SearchResultsPage(page)
    assert results.has_pagination(), "ol-pagination element should be present in the DOM"
    assert results.get_total_pages() > 1, (
        f"Expected more than 1 page for 'fiction', got: {results.get_total_pages()}"
    )
