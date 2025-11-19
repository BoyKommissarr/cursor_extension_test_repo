from behave import given, when, then
from features.pages.index_page import IndexPage
from utils.logger import get_logger

logger = get_logger("behave")

@given("I navigate to the demo page")
def step_navigate_to_demo_page(context):
    """Navigate to the demo page and store index_page in context"""
    logger.info("Navigating to demo page")
    context.index_page = IndexPage(context.page)
    context.index_page.navigate_to(context.index_page_url)
    logger.info("Successfully navigated to demo page")

@then('the page title should be "{title}"')
def step_verify_page_title(context, title):
    """Verify the page title"""
    logger.info(f"Verifying page title is: {title}")
    actual_title = context.index_page.get_title()
    assert actual_title == title, f"Expected title '{title}', but got '{actual_title}'"
    logger.info(f"Page title verified successfully: {actual_title}")

@when('I enter "{text}" in the email field')
def step_enter_email(context, text):
    """Enter text in the email field"""
    logger.info(f"Entering email: {text}")
    context.index_page.enter_email(text)
    logger.debug("Email entered successfully")

@then('the email field should contain "{expected_text}"')
def step_verify_email_field_content(context, expected_text):
    """Verify email field contains expected text"""
    logger.info(f"Verifying email field contains: {expected_text}")
    actual_value = context.index_page.get_email_value()
    assert actual_value == expected_text, f"Expected '{expected_text}', but got '{actual_value}'"
    logger.info("Email field content verified successfully")

@when('I enter "{text}" in the name field')
def step_enter_name(context, text):
    """Enter text in the name field"""
    logger.info(f"Entering name: {text}")
    context.index_page.enter_name(text)
    logger.debug("Name entered successfully")

@then('the name field should contain "{expected_text}"')
def step_verify_name_field_content(context, expected_text):
    """Verify name field contains expected text"""
    logger.info(f"Verifying name field contains: {expected_text}")
    actual_value = context.index_page.get_name_value()
    assert actual_value == expected_text, f"Expected '{expected_text}', but got '{actual_value}'"
    logger.info("Name field content verified successfully")

@then("the email field should be visible")
def step_verify_email_field_visible(context):
    """Verify email field is visible"""
    logger.info("Verifying email field is visible")
    is_visible = context.index_page.is_email_field_visible()
    assert is_visible is True, "Email field is not visible"
    logger.info("Email field visibility verified successfully")

@then('the text element should contain "{expected_text}"')
def step_verify_text_element_content(context, expected_text):
    """Verify text element contains expected text"""
    logger.info(f"Verifying text element contains: {expected_text}")
    actual_text = context.index_page.get_text_element_content()
    assert actual_text == expected_text, f"Expected '{expected_text}', but got '{actual_text}'"
    logger.info("Text element content verified successfully")

