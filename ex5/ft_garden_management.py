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
        try:
            for n in plants:
                if n["name"] == "":
                    raise PlantError("Plant name cannot be empty!")
                else:
                    self.plants.append(n)
                    print(f"Added {n["name"]} successfully")

        except PlantError as e:
            print(f"Error adding plant: {e}\n")

    def Water_plant(self, plant):
        print("Opening watering system")
        try:
            for p in plant:
                if p["water"] <= 0:
                    raise waterError("Not enough water in tank")
                else:
                    print(f"Watering {p["name"]} - success")
        except waterError as e:
            print(f"Error watering plant : {e}")
        finally:
            print("Closing watering system (cleanup)\n")

    def check_plant(self, plant):
        print("Checking plant health...")
        try:
            for a in plant:
                if a["water"] > 10:
                    raise healthError(f"Water level {a["water"]}"
                                      f"is too high (max 10)")
                elif a["water"] < 1:
                    raise healthError(f"Water level {a["water"]}"
                                      f"is too low (min 10)")
                elif a["sun"] > 12:
                    raise healthError(f"Sunlight hours {a["sun"]}"
                                      f"is too high (max 12)")
                elif a["sun"] < 2:
                    raise healthError(f"Sunlight hours {a["sun"]}"
                                      f"is too low (min 2)")
                else:
                    print(f"{a["name"]}: healthy (water: {a["water"]},"
                          f"sun: {a["sun"]})")
        except healthError as e:
            print(f"Error checking {a["name"]}: {e}")

    def garden_recovery(self, plant):
        try:
            self.Water_plant(plant)
        except GardenError as e:
            print(f"Caught GardenError: {e}")


def testDemo():
    print("=== Garden Management System ===\n")
    plants = [
            {"name": "tomato", "water": 2, "sun": 10},
            {"name": "lettuce", "water": 15, "sun": 30}
        ]
    GardenManager1 = GardenManager()
    print("Adding plants to garden...")
    GardenManager1.add_plant(plants)
    print("\nWatering plants...")
    GardenManager1.Water_plant(plants)
    GardenManager1.check_plant(plants)
    plants1 = [
            {"name": "tomato", "water": 0, "sun": 10},
            {"name": "lettuce", "water": 15, "sun": 30}
        ]

    print("\nTesting error recovery...")
    GardenManager1.garden_recovery(plants1)


testDemo()
