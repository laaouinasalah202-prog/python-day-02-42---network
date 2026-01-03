class GardenError(Exception):
    """ catch all Errors """
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def plant(name):
    """ raise plant errors """
    if (name == "Tomato"):
        raise PlantError("The tomato plant is wilting!")


def water():
    """ raise water errors """
    raise WaterError("Not enough water in the tank!")


def ErrorStatus():
    """Raise your custom errors in different situations"""
    print("=== Custom Garden Errors Demo ===\n")

    print("Testing PlantError...")

    try:
        plant("Tomato")
    except PlantError as e:
        print(f"Caught PlantError: {e}\n")

    print("Testing WaterError...")

    try:
        water()
    except WaterError as e:
        print(f"Caught WaterError: {e}\n")

    print("Testing catching all garden errors...")

    try:
        plant("Tomato")
    except GardenError as e:
        print(f"Caught a garden error: {e}")

    try:
        water()
    except GardenError as e:
        print(f"Caught a garden error: {e}\n")

    print("All custom error types work correctly!")


ErrorStatus()
