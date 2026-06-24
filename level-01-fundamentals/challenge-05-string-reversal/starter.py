def reverse_string(text):
    """
    TODO:
    Return the string with all characters in reverse order.

    Examples:
        reverse_string("hello")  should return "olleh"
        reverse_string("Python") should return "nohtyP"
        reverse_string("")       should return ""   (empty string)
        reverse_string("a")      should return "a"  (single character)
        reverse_string("12345")  should return "54321"

    Hint: Python strings support slicing with a step:
          text[::-1]  reads the string backwards (step = -1)

    This works because:
        text[start:stop:step]
        text[::-1] means: start at end, go to beginning, step -1 (backwards)
    """
    return text[::-1]
def reverse_words(sentence):
    """
    TODO:
    Return the string with all characters in reverse order.

    Examples:
        reverse_string("hello")  should return "olleh"
        reverse_string("Python") should return "nohtyP"
        reverse_string("")       should return ""   (empty string)
        reverse_string("a")      should return "a"  (single character)
        reverse_string("12345")  should return "54321"

    Hint: Python strings support slicing with a step:
          text[::-1]  reads the string backwards (step = -1)

    This works because:
        text[start:stop:step]
        text[::-1] means: start at end, go to beginning , step -1 (backward)
        """
    words = sentence.split()
    words.reverse()
    return " ".join(words)