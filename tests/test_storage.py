
import unittest
import tempfile
from pathlib import Path

from habit_tracker.habit import Habit
from habit_tracker.storage import save_habits, load_habits


class TestStorage(unittest.TestCase):

    def test_save_and_load_habits(self):
        """Check that habits can be saved and loaded correctly."""

        with tempfile.TemporaryDirectory() as temporary_directory:
            file_path = Path(temporary_directory) / "habits.json"

            original_habit = Habit("Exercise", "daily")
            original_habit.complete()

            save_habits([original_habit], file_path)
            loaded_habits = load_habits(file_path)

            self.assertEqual(len(loaded_habits), 1)
            self.assertEqual(
                loaded_habits[0].habit_id,
                original_habit.habit_id
            )
            self.assertEqual(
                loaded_habits[0].description,
                original_habit.description
            )
            self.assertEqual(
                loaded_habits[0].periodicity,
                original_habit.periodicity
            )
            self.assertEqual(
                loaded_habits[0].completions,
                original_habit.completions
            )

    def test_load_missing_file(self):
        """Check that loading a missing file returns an empty list."""

        with tempfile.TemporaryDirectory() as temporary_directory:
            file_path = Path(temporary_directory) / "missing.json"

            loaded_habits = load_habits(file_path)

            self.assertEqual(loaded_habits, [])


if __name__ == "__main__":
    unittest.main()
