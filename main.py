"""Menu for the Hostel Top 5: Rooms with Most Complaints project."""

from ranking import load_rooms, ranked_rooms, search_room, total_complaints


def show_table(rooms):
    """Print room names and complaint counts in a simple table."""
    print("\n{:<8} {:<16} {:>10}".format("Rank", "Room", "Complaints"))
    print("-" * 37)
    for position, room in enumerate(rooms, start=1):
        print("{:<8} {:<16} {:>10}".format(position, room["room"], room["complaints"]))


def main():
    try:
        rooms = load_rooms()
    except (OSError, ValueError) as error:
        print(f"Cannot start: {error}")
        return

    while True:
        print("\nHOSTEL TOP 5 ROOMS WITH MOST COMPLAINTS")
        print("1. Show top 5 rooms")
        print("2. Show all rooms")
        print("3. Search for a room")
        print("4. Show complaint summary")
        print("5. Reload data file")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_table(ranked_rooms(rooms))
            if len(rooms) < 5:
                print(f"Showing all {len(rooms)} available room(s).")
        elif choice == "2":
            show_table(sorted(rooms, key=lambda item: item["room"].casefold()))
        elif choice == "3":
            name = input("Enter the room name (example: A-101): ").strip()
            if not name:
                print("Room name cannot be blank.")
                continue
            found = search_room(rooms, name)
            if found:
                print(f"{found['room']} has {found['complaints']} complaint(s).")
            else:
                print("Room not found. Check the name and try again.")
        elif choice == "4":
            print(f"Rooms recorded: {len(rooms)}")
            print(f"Total complaints: {total_complaints(rooms)}")
            print(f"Average complaints per room: {total_complaints(rooms) / len(rooms):.2f}")
        elif choice == "5":
            try:
                rooms = load_rooms()
                print(f"Reloaded {len(rooms)} room record(s).")
            except (OSError, ValueError) as error:
                print(f"Data could not be reloaded: {error}")
        elif choice == "0":
            print("Program closed.")
            break
        else:
            print("Invalid option. Enter a number from 0 to 5.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended. Program closed safely.")

