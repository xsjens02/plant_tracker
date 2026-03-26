import sys
import db

args = sys.argv[1:]

if not args:
    print("Usage: python main.py [display]")
    sys.exit(1)

commands = args[0]

# -------------- Display Plants --------------
if commands == "display":
    plant_total, plants = db.get_plant_details()
    print(f"Amount of plants: {plant_total}\n")

    for plant in plants:
        name = plant["name"]
        if plant["common"]:
            name += f" - {plant['common']}"

        print(f"[{plant['id']}] {name} ({plant['location']})")
        print(f"    Light: {plant['light_requirments']}")
        print(f"    Target Moisture: {plant['moisture_target']}")
        print(f"    Last Watered: {plant['last_watered']}\n")

# -------------- Water Plants --------------
if commands == "water":
    if len(args) < 2:
        print("Usage: python main.py water <IDs...>")
        sys.exit(1)

    try:
        ids = [int(i) for i in args[1:]]
    except ValueError:
        print("IDs must be integers")
        sys.exit(1)

    db.water_plants(ids)