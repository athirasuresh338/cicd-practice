from app import odd_even

def test_even():
    assert odd_even(4) == "Even"

def test_odd():
    assert odd_even(3) == "Odd"