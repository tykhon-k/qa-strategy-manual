Feature: Login
  As a returning customer
  I want to sign in
  So that I can check out faster

  Scenario: Valid credentials
    Given I am on the login page
    When I sign in with valid credentials
    Then I reach my account

  Scenario: Account lockout after repeated failures
    Given I am on the login page
    When I submit an invalid password 5 times
    Then my account is temporarily locked
    And I see how to recover access
