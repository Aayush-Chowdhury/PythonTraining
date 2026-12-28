def first_invalid(values):
    for position, value in enumerate(values):
        try:
            number = float(value)

            if number < 0:
                return position, value

        except ValueError:
            return position, value

    return None


# Test cases
print(first_invalid(["120", "75.5", " 60 ", "abc", "-3"]))
print(first_invalid(["-3", "abc"]))
print(first_invalid(["10", "20"]))
