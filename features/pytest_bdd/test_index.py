import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from features.pages.index_page import IndexPage
from utils.logger import get_logger
import os

logger = get_logger("pytest_bdd")

scenarios('index.feature')

@pytest.fixture
def index_page_url():
    """Get the absolute path to index.html"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(current_dir))
    html_path = os.path.join(project_root, 'index.html')
    url = f"file://{html_path}"
    logger.debug(f"Index page URL: {url}")
    return url

@given("I navigate to the demo page", target_fixture='index_page')
def navigate_to_demo_page(page, index_page_url):
    logger.info("Navigating to demo page")
    index_page = IndexPage(page)
    index_page.navigate_to(index_page_url)
    logger.info("Successfully navigated to demo page")
    return index_page

@then(parsers.parse('the page title should be "{title}"'))
def verify_page_title(index_page, title):
    logger.info(f"Verifying page title is: {title}")
    actual_title = index_page.get_title()
    assert actual_title == title, f"Expected title '{title}', but got '{actual_title}'"
    logger.info(f"Page title verified successfully: {actual_title}")

@when(parsers.parse('I enter "{text}" in the email field'))
def enter_email(index_page, text):
    logger.info(f"Entering email: {text}")
    index_page.enter_email(text)
    logger.debug("Email entered successfully")

@then(parsers.parse('the email field should contain "{expected_text}"'))
def verify_email_field_content(index_page, expected_text):
    logger.info(f"Verifying email field contains: {expected_text}")
    actual_value = index_page.get_email_value()
    assert actual_value == expected_text, f"Expected '{expected_text}', but got '{actual_value}'"
    logger.info("Email field content verified successfully")

@when(parsers.parse('I enter "{text}" in the name field'))
def enter_name(index_page, text):
    logger.info(f"Entering name: {text}")
    index_page.enter_name(text)
    logger.debug("Name entered successfully")

@then(parsers.parse('the name field should contain "{expected_text}"'))
def verify_name_field_content(index_page, expected_text):
    logger.info(f"Verifying name field contains: {expected_text}")
    actual_value = index_page.get_name_value()
    assert actual_value == expected_text, f"Expected '{expected_text}', but got '{actual_value}'"
    logger.info("Name field content verified successfully")

@then("the email field should be visible")
def verify_email_field_visible(index_page):
    logger.info("Verifying email field is visible")
    is_visible = index_page.is_email_field_visible()
    assert is_visible is True, "Email field is not visible"
    logger.info("Email field visibility verified successfully")

@then(parsers.parse('the text element should contain "{expected_text}"'))
def verify_text_element_content(index_page, expected_text):
    logger.info(f"Verifying text element contains: {expected_text}")
    actual_text = index_page.get_text_element_content()
    assert actual_text == expected_text, f"Expected '{expected_text}', but got '{actual_text}'"
    logger.info("Text element content verified successfully")

