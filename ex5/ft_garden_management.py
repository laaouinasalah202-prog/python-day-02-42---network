class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class waterError(GardenError):
    pass


class healthError(GardenError):
    pass


class GardenManager:
    def __init__(self):
        self.plants = []

    def add_plant(self, plants):
        """ add the elements of plants to the list current instance """
        try:
            for n in plants:
                if n["name"] == "":
                    raise PlantError("Plant name cannot be empty!")
                else:
                    self.plants.append(n)
                    print(f"Added {n['name']} successfully")
        except PlantError as e:
            print(f"Error adding plant: {e}\n")

    def Water_plant(self, plant):
        """ check the water value before displaying message """
        print("Opening watering system")
        try:
            for p in plant:
                if p["water"] <= 0:
                    raise waterError("Not enough water in tank")
                else:
                    print(f"Watering {p['name']} - success")
        except waterError as e:
            print(f"Error watering plant : {e}")
        finally:
            print("Closing watering system (cleanup)\n")

    def check_plant(self, plant):
        """ check the the values of a specific plant
        if no valid raise error"""
        print("Checking plant health...")
        try:
            for a in plant:
                if a["water"] > 10:
                    raise healthError(f"Water level {a['water']}"
                                      f" is too high (max 10)")
                elif a["water"] < 1:
                    raise healthError(f"Water level {a['water']}"
                                      f" is too low (min 10)")
                elif a["sun"] > 12:
                    raise healthError(f"Sunlight hours {a['sun']}"
                                      f" is too high (max 12)")
                elif a["sun"] < 2:
                    raise healthError(f"Sunlight hours {a['sun']}"
                                      f" is too low (min 2)")
                else:
                    print(f"{a['name']}: healthy (water: {a['water']},"
                          f" sun: {a['sun']})")
        except healthError as e:
            print(f"Error checking {a['name']}: {e}")

    def garden_recovery(self, plant):
        """ shows how the parent class can catch errors """
        try:
            for p in plant:
                if p["water"] <= 0:
                    raise waterError("Not enough water in tank")
                else:
                    print(f"Watering {p['name']} - success")
        except waterError as e:
            print(f"Caught GardenError: {e}")
            print("System recovered and continuing...\n")


def testDemo():
    """ testing the class functioanality with different values"""
    print("=== Garden Management System ===\n")
    plants1 = [
            {"name": "tomato", "water": 5, "sun": 8},
            {"name": "lettuce", "water": 15, "sun": 30},
            {"name": "", "water": 5, "sun": 5}
        ]
    plants = [
            {"name": "tomato", "water": 5, "sun": 8},
            {"name": "lettuce", "water": 15, "sun": 30}
        ]
    GardenManager1 = GardenManager()
    print("Adding plants to garden...")
    GardenManager1.add_plant(plants1)
    print("\nWatering plants...")
    GardenManager1.Water_plant(plants)
    GardenManager1.check_plant(plants)
    plants2 = [
            {"name": "tomato", "water": 0, "sun": 10},
            {"name": "lettuce", "water": 15, "sun": 30},
            ""
        ]

    print("\nTesting error recovery...")
    GardenManager1.garden_recovery(plants2)
    print("Garden management system test complete!")


testDemo()
