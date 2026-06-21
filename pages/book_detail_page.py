class BookDetailPage:
    """
    Page Object for /works/<ID> and /books/<ID> pages.

    Verified selectors (from Animal_Farm_and_1984.html):
      - Title/author: MOBILE block (line 652) loads before DESKTOP (line 1967)
        so we target .mobile to avoid lazy-render timeouts.
      - Subjects path: div.subjects > div.subjects-content > div.section.link-box > ol-chip
    """

    BASE_URL = "https://openlibrary.org"

    def __init__(self, page):
        self.page = page

        # Target MOBILE block — it appears first in the DOM and is never lazy-loaded
        self._mobile = page.locator("div.work-title-and-author.mobile")
        self.title       = self._mobile.locator("h1.work-title")
        self.author_link = self._mobile.locator("h2.edition-byline a[itemprop='author']").first
        self.description = page.locator("ol-read-more.book-description")
        # Full confirmed path: div.subjects > div.subjects-content > div.section.link-box > ol-chip
        self.subjects_chips = page.locator("div.subjects div.subjects-content div.section.link-box ol-chip")
        self.cover_img   = page.locator("img[itemprop='image']").first

    def navigate_to_work(self, work_id: str):
        self.page.goto(f"{self.BASE_URL}/works/{work_id}")

    def navigate_to_edition(self, edition_id: str):
        self.page.goto(f"{self.BASE_URL}/books/{edition_id}")

    def get_title(self) -> str:
        return self.title.inner_text().strip()

    def get_author(self) -> str:
        return self.author_link.evaluate("el => el.textContent").strip()

    def has_description(self) -> bool:
        return self.description.count() > 0

    def has_subjects(self) -> bool:
        return self.subjects_chips.count() > 0

    def has_cover(self) -> bool:
        return self.cover_img.count() > 0