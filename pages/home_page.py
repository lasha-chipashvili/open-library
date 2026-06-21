class HomePage:
    URL = "https://openlibrary.org"

    def __init__(self, page):
        self.page = page
        self.search_input = page.locator('input[name="q"]').first

    def navigate(self):
        self.page.goto(self.URL)

    def search(self, query: str):
        self.search_input.fill(query)
        self.search_input.press("Enter")  # works on every page — no button selector needed
