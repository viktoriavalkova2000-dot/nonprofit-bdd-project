Feature: Donation Tracker
  As a charity staff member,
  I want to record and sum donations,
  So that I can track our fundraising progress.

  Scenario: Successfully record multiple donations and get the correct total
    Given the donation tracker is empty
    When I record a donation of 100.0
    And I record a donation of 25.50
    Then the total donation amount should be 125.50

  Scenario: Reject an invalid donation amount
    Given the donation tracker is empty
    When I try to record a donation of -10.0
    Then the system should show an error message "Invalid amount"
    And the total donation amount should be 0.0