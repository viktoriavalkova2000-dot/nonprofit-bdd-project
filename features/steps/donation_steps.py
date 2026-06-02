from behave import given, when, then

class DonationTracker:
    def __init__(self):
        self.total = 0.0
        self.last_error = None

    def add_donation(self, amount):
        if amount <= 0:
            self.last_error = "Invalid amount"
            return False
        else:
            self.total += amount
            self.last_error = None
            return True

    def get_total(self):
        return self.total
    
    def get_error(self):
        return self.last_error

@given('the donation tracker is empty')
def step_given_tracker_empty(context):
    context.tracker = DonationTracker()

@when('I record a donation of {amount:f}')
def step_when_record_donation(context, amount):
    context.tracker.add_donation(amount)

@then('the total donation amount should be {expected_total:f}')
def step_then_check_total(context, expected_total):
    assert context.tracker.get_total() == expected_total, \
        f"Expected {expected_total}, but got {context.tracker.get_total()}"

@when('I try to record a donation of {amount:f}')
def step_when_try_record_invalid_donation(context, amount):
    context.tracker.add_donation(amount)

@then('the system should show an error message "{expected_error}"')
def step_then_check_error_message(context, expected_error):
    assert context.tracker.get_error() == expected_error, \
        f"Expected error '{expected_error}', but got '{context.tracker.get_error()}'"