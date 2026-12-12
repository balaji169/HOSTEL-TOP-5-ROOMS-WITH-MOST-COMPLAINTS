"""Load and rank fictional hostel room complaint records."""

import csv
from pathlib import Path


DATA_FILE = Path(__file__).with_name("hostel.txt")


def load_rooms(path=DATA_FILE):
    """Return validated records from the comma-separated data file."""
    rooms = []
    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            required = {"room", "complaints"}
            if not reader.fieldnames or not required.issubset(reader.fieldnames):
                raise ValueError("The data file must have room and complaints columns.")
            for line_number, row in enumerate(reader, start=2):
                name = (row.get("room") or "").strip()
                if not name:
                    raise ValueError(f"Room name missing on line {line_number}.")
                try:
                    count = int(row.get("complaints", ""))
                except (TypeError, ValueError) as error:
                    raise ValueError(f"Complaint count on line {line_number} must be a whole number.") from error
                if count < 0:
                    raise ValueError(f"Complaint count on line {line_number} cannot be negative.")
                rooms.append({"room": name, "complaints": count})
    except FileNotFoundError as error:
        raise FileNotFoundError(f"Data file not found: {path}") from error
    except OSError as error:
        raise OSError(f"Could not read the data file: {error}") from error
    if not rooms:
        raise ValueError("No room records are available.")
    return rooms


def ranked_rooms(rooms, limit=5):
    """Sort by complaints descending, then room name ascending."""
    if not isinstance(limit, int) or limit < 1:
        raise ValueError("The result limit must be a positive whole number.")
    return sorted(rooms, key=lambda item: (-item["complaints"], item["room"].casefold()))[:limit]


def total_complaints(rooms):
    """Return the total complaints in all loaded records."""
    return sum(room["complaints"] for room in rooms)


def search_room(rooms, name):
    """Find one room without regard to letter case."""
    wanted = name.strip().casefold()
    return next((room for room in rooms if room["room"].casefold() == wanted), None)
