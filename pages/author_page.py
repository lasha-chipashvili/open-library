class AuthorPage:
    """
    Page Object for /authors/<ID> pages.

    Verified selectors (from George_Orwell___Open_Library.html):
      - Author name  : h1[itemprop="name"]
      - Bio text     : div[itemprop="description"]
      - Works list   : li.searchResultItem   (same card component as search results)
      - Pagination   : div.ol-pagination-wrapper
    """

    BASE_URL = "https://openlibrary.org"

    def __init__(self, page):
        self.page = page
        self.author_name     = page.locator('h1[itemprop="name"]')
        self.bio             = page.locator('div[itemprop="description"]')
        self.works_items     = page.locator("li.searchResultItem")
        self.pagination_wrap = page.locator("div.ol-pagination-wrapper")

    # ------------------------------------------------------------------ navigation

    def navigate(self, author_id: str):
        """e.g. author_id = 'OL118077A'"""
        # self.page.goto(f"{self.BASE_URL}/authors/{author_id}")
        self.page.goto(
            f"{self.BASE_URL}/authors/{author_id}",
            wait_until="domcontentloaded",
            timeout=60_000
        )


    # ------------------------------------------------------------------ accessors

    def get_name(self) -> str:
        return self.author_name.inner_text().strip()

    def get_work_count(self) -> int:
        """Number of work cards currently visible on the page."""
        return self.works_items.count()

    def has_bio(self) -> bool:
        return self.bio.count() > 0

    def has_pagination(self) -> bool:
        # return self.pagination_wrap.is_visible()
        return self.page.locator(
            "div.ol-pagination-wrapper"
        ).count() > 0