import pytest
from pages.author_page import AuthorPage
from playwright.sync_api import expect

def test_author_page_displays_name(page):
    # [AI-generated, modified]
    # Checks that an author page renders the author's name in h1[itemprop="name"].
    # OL118077A = George Orwell — a stable, high-confidence record.
    author = AuthorPage(page)
    author.navigate("OL118077A")
    # page.wait_for_selector('h1[itemprop="name"]')
    expect(author.author_name).to_be_visible()

    name = author.get_name()
    assert "Orwell" in name, f"Expected Orwell in name, got: {name}"


def test_author_page_lists_works(page):
    # [AI-generated]
    # Checks that work cards (li.searchResultItem) are rendered on the author page.
    # The author page reuses the same card component as search results.
    author = AuthorPage(page)
    author.navigate("OL118077A")
    # page.wait_for_selector("li.searchResultItem")

    expect(author.works_items.first).to_be_visible()
    assert author.get_work_count() > 0, "Expected at least one work listed"


def test_prolific_author_has_pagination(page):
    # [AI-generated]
    # Checks that an author with many works shows pagination controls.
    # Orwell has enough works that OL paginates the list.
    author = AuthorPage(page)
    author.navigate("OL118077A")
    # page.wait_for_selector("li.searchResultItem")

    expect(author.works_items.first).to_be_visible()
    assert author.has_pagination(), "Expected pagination for a prolific author"


def test_author_page_has_bio(page):
    # [AI-generated, modified]
    # WHAT THE AI MISSED: The AI generated tests for name and work list but
    # never checked the biography block, which is a distinct section at the
    # top of the author page.
    # HOW I FOUND IT: Exploring the George Orwell author page I saw a
    # prominent biographical paragraph rendered inside div[itemprop="description"].
    # WHAT THIS CHECKS: That the bio section exists and contains readable text.
    author = AuthorPage(page)
    author.navigate("OL118077A")
    # page.wait_for_selector('div[itemprop="description"]')

    expect(author.bio).to_be_visible()

    assert author.has_bio(), "Expected a biography section on the author page"
    bio_text = author.bio.inner_text().strip()
    assert len(bio_text) > 20, "Bio text should not be near-empty"


def test_nonexistent_author_id_shows_error_page(page):
    # [Student - written]
    """
    ტესტი ამოწმებს, რომ არარსებული ID-ით ავტორის ძებნისას სისტემა 404-შეცდომის
    გვერდზე ამისამართებს მომხმარებელს.
    """
    page.goto("https://openlibrary.org/authors/OL9999999999A")
    page.wait_for_load_state("domcontentloaded")

    error_header = page.locator("#contentHead h1")
    error_header.wait_for(state="visible")

    body_text = error_header.inner_text().lower()

    assert "404" in body_text, (
        f"Expected '404' in #contentHead h1, got: '{body_text}'"
    )