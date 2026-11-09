import json
from pathlib import Path

from habit_tracker.habit import Habit


# Define the location of the JSON storage file.
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "habits.json"


def save_habits(habits, file_path=DATA_FILE):
    """Save a list of Habit objects to a JSON file."""

    file_path = Path(file_path)

    # Make sure the data directory exists.
    file_path.parent.mkdir(parents=True, exist_ok=True)

    # Convert each Habit object into a dictionary.
    habit_data = [habit.to_dict() for habit in habits]

    # Write the data to the JSON file.
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(habit_data, file, indent=4)



def load_habits(file_path=DATA_FILE):
    """Load habits from a JSON file and return Habit objects."""

    file_path = Path(file_path)

    # Return an empty list if the file does not exist.
    if not file_path.exists():
        return []

    # Read the saved JSON data.
    with file_path.open("r", encoding="utf-8") as file:
        content = file.read().strip()

    # Return an empty list if the file is empty.
    if not content:
        return []

    # Convert the JSON data into Habit objects.
    habit_data = json.loads(content)

    return [Habit.from_dict(data) for data in habit_data]
