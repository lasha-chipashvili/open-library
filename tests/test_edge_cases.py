
import pytest
import re
from pages.home_page import HomePage
from pages.search_results_page import  SearchResultsPage
from pages.book_detail_page import BookDetailPage


def test_pagination_total_pages_exceeds_500(page):
    # [Student-written]
    """
    ტესტი ამოწმებს კონკრეტული სიტყვის ძებნისას 500-ზე მეტი გვერდი ბრუნდება თ არა.
    ეს იმისთვის არის საჭირო, რომ შემდგომ, გაიტესტოს, ბრუნდება თუ არა შედეგი 501-ე
    გვერდზე, რაც  მანუალური ტესტირებისას აღმოჩნდა, რომ შედეგი აღარ ბრუნდება.
    """
    page.goto("https://openlibrary.org/search/inside?q=the")
    page.wait_for_load_state("domcontentloaded")

    pagination = page.locator("ol-pagination")
    pagination.wait_for(state="attached")

    total_pages_attr = pagination.get_attribute("total-pages")
    assert total_pages_attr is not None, "ol-pagination should have a total-pages attribute"

    total_pages = int(total_pages_attr)
    assert total_pages > 500, (
        f"Expected more than 500 pages for a broad full-text query, got: {total_pages}"
    )


def test_search_pagination_breaks_at_page_501(page):
    # [Student-written]
    """
    ტესტი ამოწმებს, რომ ისეთ მოთხოვნაზე რომელსაც ბევრი შედეგი აქვს, პაგინაციის ფუნქცია 501-ე
    გვერდზე უფუნქციო ხდება.
    """
    # 1. Directly navigate to the deep pagination URL for the search query
    page.goto("https://openlibrary.org/search?q=the&page=501")

    # 2. Wait for the core layout elements to load
    page.wait_for_load_state("domcontentloaded")

    # 3. Check for the general error layout elements (like #contentHead)
    # or assert that standard search result components are missing
    error_header = page.locator("#searchResultsError")
    search_results = page.locator(".search-results")  # Or whatever your standard results container class is

    # If the system drops to a 404 page:
    if error_header.is_visible():
        body_text = error_header.inner_text().lower()
        assert (
                "404" in body_text
                or "not found" in body_text
                or "error" in body_text
                or "No Search Inside text matched your search" in body_text
        ), "Expected an error message when reaching the 501 page limitation"
    else:
        # Alternatively, check if the standard search results component completely failed to render
        # or if an explicit site error wrapper popped up.
        assert not search_results.is_visible(), "Search results shouldn't render beyond page 500"


def test_unauthorized_user_sees_login_signup_and_borrowed_book(page):
    """
    ტესტი ამოწმებს, აქვს თუ არა არაავტორიზებულ მომხმარებელს წვდომა სხვა მომხმარელბის
    მონაცემზე, მაგალითარ რომელი წიგნის წაკითხვა სურს.
    (ტესტი წარმატებით გადის, თუ მოიპოვებს წვდომას, მაგრამ დასადგენია, ეს აპლიკაციის
    მიზანმიმართული ქცევაა თუ ბაგია და ამით მომხმარებლების პრივატულობა ირღვევა)
    """

    page.goto("https://openlibrary.org/people/lasha_chipashvili/books")
    page.wait_for_load_state("domcontentloaded")

    login_btn  = page.locator("a.btn[href='/account/login']").first
    signup_btn = page.locator("a.btn.primary[href='/account/create']").first
    assert login_btn.is_visible(),  "'Log In' should be visible to an unauthenticated user"
    assert signup_btn.is_visible(), "'Sign Up' should be visible to an unauthenticated user"

    want_to_read_section = page.locator("div.carousel-section").filter(
        has=page.locator("a[href*='want-to-read']")
    )
    book_card = want_to_read_section.locator("div.book.carousel__item").first
    assert book_card.is_visible(), "Expected a book card in the 'Want to Read' carousel"
