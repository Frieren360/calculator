import re

from calculator import add, subtract, multiply, divide

# decimal numbers only
NUMBER_RE = re.compile(r"[+-]?(\d+(\.\d*)?|\.\d+)")

OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}

def parse_number(text):
    if not NUMBER_RE.fullmatch(text):
        return None
    return float(text)

def error(code):
    return ("ERROR", "", code)

def process_calculation(operation, a_text, b_text):
    operation = operation.strip()
    a_text = a_text.strip()
    b_text = b_text.strip()

    func = OPERATIONS.get(operation)
    if func is None:
        return error("UNKNOWN_OPERATION")

    a = parse_number(a_text)
    b = parse_number(b_text)
    if a is None or b is None:
        return error("INVALID_NUMBER")

    if operation == "divide" and b == 0:
        return error("DIVISION_BY_ZERO")

    return ("OK", func(a, b), "")
