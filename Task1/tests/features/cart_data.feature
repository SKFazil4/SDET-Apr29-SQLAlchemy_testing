Feature: Load API cart data into DB

  Scenario: Insert carts and products into database
    Given I have API cart data
    When I insert cart data into database
    Then data should be stored successfully