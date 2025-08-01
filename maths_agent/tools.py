def multiply(a: int, b: int) -> int:
    """
    Multiply inputs.

    Args
    ----
    a: int
        First input.
    b: int
        Last input.

    Returns
    -------
    int
        Multiplication result.
    """

    return a * b


def add(a: int, b: int) -> int:
    """
    Add inputs.

    Args
    ----
    a: int
        First input.
    b: int
        Last input.

    Returns
    -------
    int
        Addition result.
    """

    return a + b


def divide(a: int, b: int) -> int:
    """
    Divide inputs.

    Args
    ----
    a: int
        First input.
    b: int
        Last input.

    Returns
    -------
    int
        Divition result.
    """

    return a / b


tools = [add, multiply, divide]
