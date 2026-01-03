def check_plant_health(plant_name, water_level, sunlight_hours):
    """ check plant and water_level and sunlight_hours
    is valid amd raise  appropriate errors """
    if plant_name == "":
        raise ValueError("Error: Plant name cannot be empty!")

    if water_level < 1:
        raise ValueError(f"Error: Water level "
                         f"{water_level} is too low (min 1)\n")
    elif water_level > 10:
        raise ValueError(f"Error: Water level {water_level} "
                         f"is too high (max 10)\n")

    if sunlight_hours < 2:
        raise ValueError(f"Error: Sunlight hours {sunlight_hours}"
                         f"is too low (min 2)\n")
    elif sunlight_hours > 12:
        raise ValueError(f"Error: Sunlight hours {sunlight_hours}"
                         f"is too high (max 12)\n")


def test_plant_checks():
    """testing with different values"""
    print("=== Garden Plant Health Checker ===\n")
    print("Testing good values...")

    try:
        check_plant_health("tomato", 2, 5)
        print("Plant 'tomato' is healthy!\n")
    except ValueError as e:
        print(f"{e}\n")

    print("Testing empty plant name...")

    try:
        check_plant_health("", 2, 5)
    except ValueError as e:
        print(f"{e}\n")

    print("Testing bad water level...")

    try:
        check_plant_health("tomato", 15, 5)
    except ValueError as e:
        print(f"{e}")

    print("Testing bad sunlight hours...")

    try:
        check_plant_health("tomato", 3, 0)
    except ValueError as e:
        print(f"{e}")

    print("All error raising tests completed!")


test_plant_checks()
