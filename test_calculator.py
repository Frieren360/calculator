from calculator import add, subtract, multiply, divide, CircleArea

def test_add():
    assert add(2, 3) == 5

def test_divide():
    assert divide(6, 2) == 3

def test_subtract():
    assert subtract(7, 2) == 5

def test_multiply():
    assert multiply(3, 6) == 18

def test_circleArea():
    assert CircleArea(-4) == "Error"

def test_multiply_odd():
    a, b = 5, 7
    result = multiply(a, b)
    assert result == 35
