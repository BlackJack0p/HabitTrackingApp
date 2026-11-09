import unittest

from habit_tracker.habit import Habit


class TestHabit(unittest.TestCase):

    def test_create_daily_habit(self):
        habit = Habit("Exercise", "daily")

        self.assertEqual(habit.description, "Exercise")
        self.assertEqual(habit.periodicity, "daily")
        self.assertIsNotNone(habit.habit_id)
        self.assertIsNotNone(habit.created_at)
        self.assertEqual(habit.completions, [])

    def test_create_weekly_habit(self):
        habit = Habit("Weekly planning", "weekly")

        self.assertEqual(habit.periodicity, "weekly")

    def test_complete_habit(self):
        habit = Habit("Reading", "daily")

        completion_time = habit.complete()

        self.assertEqual(len(habit.completions), 1)
        self.assertEqual(habit.completions[0], completion_time)

    def test_invalid_periodicity(self):
        with self.assertRaises(ValueError):
            Habit("Exercise", "monthly")

    def test_empty_description(self):
        with self.assertRaises(ValueError):
            Habit("", "daily")

    def test_convert_to_dictionary(self):
        habit = Habit("Exercise", "daily")

        habit_data = habit.to_dict()

        self.assertEqual(habit_data["description"], "Exercise")
        self.assertEqual(habit_data["periodicity"], "daily")

    def test_recreate_habit_from_dictionary(self):
        original = Habit("Reading", "daily")
        original.complete()

        habit_data = original.to_dict()
        restored = Habit.from_dict(habit_data)

        self.assertEqual(restored.habit_id, original.habit_id)
        self.assertEqual(restored.description, original.description)
        self.assertEqual(restored.completions, original.completions)


if __name__ == "__main__":
    unittest.main()
