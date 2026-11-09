import unittest
from datetime import datetime, timedelta

from habit_tracker.habit import Habit
from habit_tracker.analytics import (
    get_all_habits,
    get_habits_by_periodicity,
    get_completion_periods,
    get_longest_streak,
    get_longest_streak_across_habits,
    get_longest_streak_for_habit
)


class TestAnalytics(unittest.TestCase):

    def create_habit_with_completions(
        self, description, periodicity, dates
    ):
        """Create a habit with predefined completion timestamps."""

        habit = Habit(description, periodicity)
        habit.completions = [
            datetime.fromisoformat(date).isoformat()
            for date in dates
        ]

        return habit

    def test_get_all_habits(self):
        habit1 = Habit("Exercise", "daily")
        habit2 = Habit("Reading", "daily")

        result = get_all_habits([habit1, habit2])

        self.assertEqual(len(result), 2)

    def test_get_habits_by_periodicity(self):
        daily = Habit("Exercise", "daily")
        weekly = Habit("Planning", "weekly")

        result = get_habits_by_periodicity(
            [daily, weekly], "daily"
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].description, "Exercise")

    def test_get_daily_completion_periods(self):
        habit = self.create_habit_with_completions(
            "Exercise",
            "daily",
            [
                "2026-10-01T08:00:00",
                "2026-10-01T18:00:00",
                "2026-10-02T08:00:00"
            ]
        )

        periods = get_completion_periods(habit)

        self.assertEqual(len(periods), 2)

    def test_get_weekly_completion_periods(self):
        habit = self.create_habit_with_completions(
            "Planning",
            "weekly",
            [
                "2026-10-05T08:00:00",
                "2026-10-07T08:00:00",
                "2026-10-12T08:00:00"
            ]
        )

        periods = get_completion_periods(habit)

        self.assertEqual(len(periods), 2)

    def test_daily_longest_streak(self):
        habit = self.create_habit_with_completions(
            "Exercise",
            "daily",
            [
                "2026-10-01T08:00:00",
                "2026-10-02T08:00:00",
                "2026-10-03T08:00:00",
                "2026-10-05T08:00:00"
            ]
        )

        self.assertEqual(get_longest_streak(habit), 3)

    def test_weekly_longest_streak(self):
        habit = self.create_habit_with_completions(
            "Planning",
            "weekly",
            [
                "2026-10-05T08:00:00",
                "2026-10-12T08:00:00",
                "2026-10-19T08:00:00",
                "2026-11-02T08:00:00"
            ]
        )

        self.assertEqual(get_longest_streak(habit), 3)

    def test_empty_habit_streak(self):
        habit = Habit("Exercise", "daily")

        self.assertEqual(get_longest_streak(habit), 0)

    def test_longest_streak_across_habits(self):
        habit1 = self.create_habit_with_completions(
            "Exercise",
            "daily",
            [
                "2026-10-01T08:00:00",
                "2026-10-02T08:00:00"
            ]
        )

        habit2 = self.create_habit_with_completions(
            "Reading",
            "daily",
            [
                "2026-10-01T08:00:00",
                "2026-10-02T08:00:00",
                "2026-10-03T08:00:00"
            ]
        )

        result = get_longest_streak_across_habits(
            [habit1, habit2]
        )

        self.assertEqual(result.description, "Reading")

    def test_longest_streak_for_habit(self):
        habit = self.create_habit_with_completions(
            "Exercise",
            "daily",
            [
                "2026-10-01T08:00:00",
                "2026-10-02T08:00:00",
                "2026-10-03T08:00:00"
            ]
        )

        result = get_longest_streak_for_habit(
            [habit], habit.habit_id
        )

        self.assertEqual(result, 3)

    def test_missing_habit_streak(self):
        result = get_longest_streak_for_habit(
            [], "unknown-id"
        )

        self.assertIsNone(result)

    def test_empty_habit_list(self):
        result = get_longest_streak_across_habits([])

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
