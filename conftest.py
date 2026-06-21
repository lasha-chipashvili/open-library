import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def browser_instance():
    """Single browser process shared across the whole test session."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture
def page(browser_instance):
    """
    Fresh browser context + page per test.
    - 20 s default timeout (OL can be slow)
    - viewport set so the desktop layout renders (avoids mobile-only elements)
    """
    context = browser_instance.new_context(
        viewport={"width": 1280, "height": 800},
        user_agent=(
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0 Safari/537.36"
        ),
    )
    p = context.new_page()
    p.set_default_timeout(60_000)
    yield p
    context.close()