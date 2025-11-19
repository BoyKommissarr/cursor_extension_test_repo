from behave import fixture, use_fixture
from playwright.sync_api import sync_playwright, Browser, Page
import os
from utils.logger import setup_logger

# Setup logger for behave
logger = setup_logger("behave")

@fixture
def browser(context):
    """Setup browser for behave tests"""
    logger.info("Initializing Playwright")
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    context.playwright = playwright
    context.browser = browser
    logger.info("Browser launched successfully")
    yield browser
    logger.info("Closing browser")
    browser.close()
    playwright.stop()

@fixture
def page(context):
    """Setup page for behave tests"""
    logger.info("Creating new page")
    page = context.browser.new_page()
    context.page = page
    yield page
    logger.info("Closing page")
    page.close()

def before_scenario(context, scenario):
    """Setup before each scenario"""
    logger.info(f"Starting scenario: {scenario.name}")
    use_fixture(browser, context)
    use_fixture(page, context)
    
    # Set up index_page_url
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(current_dir))
    html_path = os.path.join(project_root, 'index.html')
    context.index_page_url = f"file://{html_path}"
    logger.debug(f"Index page URL: {context.index_page_url}")

def after_scenario(context, scenario):
    """Cleanup after each scenario"""
    if scenario.status == "passed":
        logger.info(f"Scenario PASSED: {scenario.name}")
    elif scenario.status == "failed":
        logger.error(f"Scenario FAILED: {scenario.name}")
    else:
        logger.warning(f"Scenario {scenario.status.upper()}: {scenario.name}")

def before_feature(context, feature):
    """Setup before each feature"""
    logger.info(f"Starting feature: {feature.name}")

def after_feature(context, feature):
    """Cleanup after each feature"""
    logger.info(f"Completed feature: {feature.name}")

