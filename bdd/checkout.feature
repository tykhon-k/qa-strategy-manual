Feature: Checkout and payment
  As a shopper
  I want to pay for the items in my cart
  So that my order is placed

  Background:
    Given I am logged in
    And my cart contains an eligible item

  Scenario: Successful payment with a valid card
    When I pay with a valid card
    Then my order is confirmed
    And I receive an order confirmation

  Scenario: Declined card is recoverable
    When I pay with a declined card
    Then I see a recoverable payment error
    And I remain on the payment step

  Scenario Outline: Discount code validation
    When I apply the discount code "<code>"
    Then the code is "<result>"

    Examples:
      | code        | result   |
      | ABC12       | rejected |
      | ABC123      | accepted |
      | ABC1234567  | accepted |
      | ABC12345678 | rejected |
