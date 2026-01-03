def water_plants(plant_list):
    print("Opening watering system")

    try:
        for plant in plant_list:
            if plant is None:
                raise ValueError("invalide plant")
            print(f"Watering {plant}")
    except ValueError as e:
        print(f"Error: Cannot water None - {e}")
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system():
    plant = ["tomato", "lettuce", "carrots"]
    plant1 = ["tomato", None, "carrots"]

    print("=== Garden Watering System ===\n")
    print("Testing normal watering...")
    water_plants(plant)
    print("Watering completed successfully!\n")
    print("Testing with error...")
    water_plants(plant1)

    print("\nCleanup always happens, even with errors!")


test_watering_system()
