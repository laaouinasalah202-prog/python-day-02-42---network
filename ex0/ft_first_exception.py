def check_temperature(temp_str):
    """ check if the temperature is between 0 and 40 """
    print(f"Testing temperature: {temp_str}")

    try:
        a = int(temp_str)
        if a < 0:
            print(f"Error: {a}°C is too cold for plants (min 0°C)\n")
        elif a > 40:
            print(f"Error: {a}°C is too hot for plants (max 40°C)\n")
        else:
            print(f"Temperature {a}°C is perfect for plants!\n")
            return a

    except ValueError:
        print(f"Error: {temp_str} is not a valid number\n")


def test_temperature_input():
    """ testing with different temperature values"""
    print("=== Garden Temperature Checker ===\n")
    check_temperature("25")
    check_temperature("abc")
    check_temperature("100")
    check_temperature("-50")
    print("All tests completed - program didn't crash!")


test_temperature_input()
