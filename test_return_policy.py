import pytest
from return_policy import check_return_eligibility


def test_eligible_within_7_days():
     res = check_return_eligibility("Aarav", "Wireless Mouse", 4)
     assert res["status"] == "Eligible for Return"


def test_eligible_on_7th_day():
     res = check_return_eligibility("Diya", "Headphones", 7)
     assert res["status"] == "Eligible for Return"


def test_not_eligible_after_7_days():
     res = check_return_eligibility("Rohan", "Keyboard", 10)
     assert res["status"] == "Not Eligible for Return"


def test_negative_days_error():
     with pytest.raises(ValueError):
       check_return_eligibility("Neha", "Laptop Bag", -1)