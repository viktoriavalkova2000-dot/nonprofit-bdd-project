##  Project Overview
This project demonstrates **Behaviour-Driven Development (BDD)** using Python and the Behave framework. It implements a simple Donation Tracker system for a non-profit organisation to record and sum donations.

##  Features
- Record multiple donations and calculate total amount
- Validate donation amounts (reject negative or zero values)
- BDD scenarios covering **normal cases** and **edge cases**

##  BDD Scenarios

### Normal Case
```gherkin
Scenario: Successfully record multiple donations and get the correct total
  Given the donation tracker is empty
  When I record a donation of 100.0
  And I record a donation of 25.50
  Then the total donation amount should be 125.50

### Edge Case
Scenario: Reject an invalid donation amount
  Given the donation tracker is empty
  When I try to record a donation of -10.0
  Then the system should show an error message "Invalid amount"
  And the total donation amount should be 0.0
