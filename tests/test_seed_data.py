import unittest

from habit_tracker.seed_data import create_predefined_habits


class TestSeedData(unittest.TestCase):

    def setUp(self):
        """Load the predefined example habits."""

        self.habits = create_predefined_habits()

    def test_create_five_predefined_habits(self):
        self.assertEqual(len(self.habits), 5)

    def test_daily_and_weekly_habits_exist(self):
        daily_habits = [
            habit for habit in self.habits
            if habit.periodicity == "daily"
        ]

        weekly_habits = [
            habit for habit in self.habits
            if habit.periodicity == "weekly"
        ]

        self.assertEqual(len(daily_habits), 3)
        self.assertEqual(len(weekly_habits), 2)

    def test_all_habits_have_four_weeks_of_data(self):
        for habit in self.habits:
            with self.subTest(habit=habit.description):
                if habit.periodicity == "daily":
                    self.assertGreaterEqual(
                        len(habit.completions), 20
                    )
                else:
                    self.assertEqual(
                        len(habit.completions), 4
                    )

    def test_predefined_habits_have_creation_dates(self):
        for habit in self.habits:
            self.assertEqual(
                habit.created_at,
                "2026-10-05T08:00:00"
            )

    def test_predefined_habit_descriptions(self):
        descriptions = [
            habit.description for habit in self.habits
        ]

        self.assertIn("Morning exercise", descriptions)
        self.assertIn("Read for 20 minutes", descriptions)
        self.assertIn("Drink enough water", descriptions)
        self.assertIn("Weekly planning", descriptions)
        self.assertIn("Coding practice", descriptions)


if __name__ == "__main__":
    unittest.main()
