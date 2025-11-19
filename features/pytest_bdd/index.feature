Feature: Demo Page Tests

  Scenario: Verify page loads successfully
    Given I navigate to the demo page
    Then the page title should be "Demo Page"

  Scenario: Enter email in email field
    Given I navigate to the demo page
    When I enter "test@example.com" in the email field
    Then the email field should contain "test@example.com"

  Scenario: Enter name in name field
    Given I navigate to the demo page
    When I enter "John Doe" in the name field
    Then the name field should contain "John Doe"

  Scenario: Verify email field is visible
    Given I navigate to the demo page
    Then the email field should be visible

  Scenario: Verify text element content
    Given I navigate to the demo page
    Then the text element should contain "I don't know I have nothing to say"

