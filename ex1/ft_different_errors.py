def garden_operations():
    """ demonstrates common errors """
    print("Testing ValueError...")
    try:
        int("sos")
    except ValueError as e:
        print(f"Caught ValueError: {e}\n")

    print("Testing ZeroDivisionError...")
    try:
        print(9/0)
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}\n")

    print("Testing FileNotFoundError...")
    try:
        open("missing.txt")
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: {e}\n")

    print("Testing KeyError...")
    try:
        fruit = {"name": "apple", "color": "red"}
        print(fruit["missing\\_plant"])
    except KeyError as e:
        print(f"Caught KeyError: {e}\n")
    print("Testing multiple errors together...")
    try:
        int("test")
        print(1/0)
    except (ZeroDivisionError, ValueError):
        print("Caught an error, but program continues!\n")


def test_error_types():
    """Shows each type of error happening"""
    print("=== Garden Error Types Demo ===\n")
    garden_operations()
    print("All error types tested successfully!")


test_error_types()
