Feature: Validate cart data between API and Database

  Scenario: Validate cart 1 data matches API and DB
    Given I fetch cart data from API with id 1
    When I fetch cart data from database with id 1
    And I fetch product data from database
    Then cart level data should match
    And product level data should match

  Scenario: Validate all carts and products match between API and DB
    Given I fetch all carts data from API
    When I fetch all carts data from database
    Then all cart level data should match
    And all product level data should match