def get_type_name(value):
    """
    Return the type name of the given value as a string.
    """
    return type(value).__name__


def is_integer(value):
    """
    Return True if the value is an integer (excluding bool), False otherwise.
    """
    return isinstance(value, int) and not isinstance(value, bool)


def is_string(value):
    """
    Return True if the value is a string, False otherwise.
    """
    return isinstance(value, str)


def convert_to_int(value):
    """
    Convert the given value to an integer and return it.
    """
    return int(value)


def convert_to_string(value):
    """
    Convert the given value to a string and return it.
    """
    return str(value)


def add_numbers(a, b):
    """
    Add two numbers together and return the result.
    """
    return a + b