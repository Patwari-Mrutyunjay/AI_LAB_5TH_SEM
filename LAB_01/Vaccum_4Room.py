# Vacuum Cleaner Agent for 4 Rooms

# 0 = Dirty, 1 = Clean
rooms = {
    "Room 1": 0,
    "Room 2": 0,
    "Room 3": 0,
    "Room 4": 0
}

# Starting position of vacuum cleaner
current_room = "Room 1"

print("Initial Room Status:")
print(rooms)

print("\nVacuum Cleaner Starting...\n")

# Visit each room
for room in rooms:
    current_room = room

    print("Vacuum is in", current_room)

    # Check whether the room is dirty
    if rooms[current_room] == 0:
        print("Room is Dirty -> Cleaning...")
        rooms[current_room] = 1
        print("Room is now Clean")
    else:
        print("Room is already Clean")

    print()

print("Final Room Status:")
print(rooms)

print("\nAll rooms are clean!")