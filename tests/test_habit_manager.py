import unittest
from unittest.mock import patch

from habit_tracker.habit_manager import HabitManager


class TestHabitManager(unittest.TestCase):

    def setUp(self):
        """Prepare an isolated HabitManager for each test."""

        self.load_patcher = patch(
            "habit_tracker.habit_manager.load_habits",
            return_value=[]
        )
        self.save_patcher = patch(
            "habit_tracker.habit_manager.save_habits"
        )

        self.load_patcher.start()
        self.mock_save = self.save_patcher.start()

        self.addCleanup(self.load_patcher.stop)
        self.addCleanup(self.save_patcher.stop)

        self.manager = HabitManager()

    def test_add_habit(self):
        habit = self.manager.add_habit("Exercise", "daily")

        self.assertEqual(len(self.manager.get_all_habits()), 1)
        self.assertEqual(habit.description, "Exercise")
        self.mock_save.assert_called_once()

    def test_find_habit(self):
        habit = self.manager.add_habit("Reading", "daily")

        found_habit = self.manager.get_habit(habit.habit_id)

        self.assertEqual(found_habit, habit)

    def test_find_missing_habit(self):
        found_habit = self.manager.get_habit("unknown-id")

        self.assertIsNone(found_habit)

    def test_complete_habit(self):
        habit = self.manager.add_habit("Exercise", "daily")

        result = self.manager.complete_habit(habit.habit_id)

        self.assertTrue(result)
        self.assertEqual(len(habit.completions), 1)

    def test_complete_missing_habit(self):
        result = self.manager.complete_habit("unknown-id")

        self.assertFalse(result)

    def test_delete_habit(self):
        habit = self.manager.add_habit("Reading", "daily")

        result = self.manager.delete_habit(habit.habit_id)

        self.assertTrue(result)
        self.assertEqual(len(self.manager.get_all_habits()), 0)

    def test_delete_missing_habit(self):
        result = self.manager.delete_habit("unknown-id")

        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
