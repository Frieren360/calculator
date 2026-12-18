from calculator import add, subtract, multiply, divide

def process_calculation(operation, a_text, b_text):
    # remove whitespace
    operation = operation.strip()
    a_text = a_text.strip()
    b_text = b_text.strip()

    # check operation
    operations = {"add": add, "subtract": subtract, "multiply": multiply, "divide": divide}

    if operation not in operations:
        return ("ERROR", "", "UNKNOWN_OPERATION")

    # check whether operands are valid numbers
    try:
        if not a_text or not b_text:
            return ("ERROR", "", "INVALID_NUMBER")
        a = float(a_text)
        b = float(b_text)

    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")

    # check division by zero
    if operation == "divide" and b == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")

    # perform calculation
    result = operations[operation](a, b)
    return ("OK", result, "")
