import pytest
from blood_donation import check_eligibility

def test_eligible_person():
    assert check_eligibility(25, 55) == "Eligible for blood donation"

def test_minimum_age():
    assert check_eligibility(18, 50) == "Eligible for blood donation"

def test_maximum_age():
    assert check_eligibility(65, 60) == "Eligible for blood donation"

def test_below_minimum_age():
    assert check_eligibility(17, 55) == "Not eligible for blood donation"

def test_above_maximum_age():
    assert check_eligibility(66, 55) == "Not eligible for blood donation"

def test_below_minimum_weight():
    assert check_eligibility(25, 49) == "Not eligible for blood donation"

def test_both_conditions_fail():
    assert check_eligibility(17, 45) == "Not eligible for blood donation"