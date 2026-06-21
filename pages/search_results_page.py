class SearchResultsPage:
    """
    Page Object for /search?q=... result pages.

    Verified selectors (from search___Open_Library.html):
      - Result items    : li.searchResultItem          — each book card
      - Book title link : .resultTitle h3.booktitle a  — inside a result item
      - Author link     : span.bookauthor a            — inside a result item
      - Stats bar       : div.search-results-stats     — "57,914 hits" text
      - Pagination      : div.ol-pagination-wrapper    — wraps <ol-pagination> web component
    """

    def __init__(self, page):
        self.page = page
        self.result_items     = page.locator("li.searchResultItem")
        self.stats_bar        = page.locator("div.search-results-stats")
        self.pagination_wrap  = page.locator("div.ol-pagination-wrapper")

    # ------------------------------------------------------------------ counts

    def get_result_count(self) -> int:
        """Number of book cards visible on the current page."""
        return self.result_items.count()

    def get_stats_text(self) -> str:
        """Raw text like '57,914 hits' from the results header."""
        return self.stats_bar.inner_text().strip()

    # ------------------------------------------------------------------ titles

    def get_first_result_title(self) -> str:
        return (
            self.result_items.first
            .locator(".resultTitle h3.booktitle a")
            .inner_text()
            .strip()
        )

    def get_all_titles(self) -> list[str]:
        return [
            self.result_items.nth(i)
            .locator(".resultTitle h3.booktitle a")
            .inner_text()
            .strip()
            for i in range(self.get_result_count())
        ]

    # ------------------------------------------------------------------ navigation

    def click_first_result(self):
        """Click the title link of the very first result card."""
        self.result_items.first.locator(".resultTitle h3.booktitle a").click()

    # ------------------------------------------------------------------ pagination

    def has_pagination(self) -> bool:
        # ol-pagination is a custom web component — check DOM presence, not visibility,
        # because it isn't painted until JS upgrades it.
        return self.pagination_wrap.locator("ol-pagination").count() > 0

    def get_total_pages(self) -> int:
        value = self.pagination_wrap.locator("ol-pagination").get_attribute("total-pages")
        return int(value) if value else 0