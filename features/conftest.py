import pytest
from playwright.sync_api import sync_playwright, Page, Browser
from typing import Generator
from utils.logger import setup_logger

# Setup logger for pytest-bdd
logger = setup_logger("pytest_bdd")

@pytest.fixture(scope="session")
def playwright():
    logger.info("Initializing Playwright")
    with sync_playwright() as p:
        yield p
    logger.info("Playwright session ended")

@pytest.fixture(scope="function")
def browser(playwright) -> Generator[Browser, None, None]:
    logger.info("Launching browser")
    browser = playwright.chromium.launch(headless=False)
    yield browser
    logger.info("Closing browser")
    browser.close()

@pytest.fixture(scope="function")
def page(browser) -> Generator[Page, None, None]:
    logger.info("Creating new page")
    page = browser.new_page()
    yield page
    logger.info("Closing page")
    page.close()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to log test results"""
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        if rep.failed:
            logger.error(f"Test FAILED: {item.name}")
        elif rep.passed:
            logger.info(f"Test PASSED: {item.name}")
        else:
            logger.warning(f"Test SKIPPED: {item.name}")

