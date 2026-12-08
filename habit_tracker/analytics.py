from datetime import datetime, timedelta


def get_all_habits(habits):
    """Return all currently tracked habits."""

    return list(habits)


def get_habits_by_periodicity(habits, periodicity):
    """Return habits matching a specific periodicity."""

    return list(
        filter(
            lambda habit: habit.periodicity == periodicity,
            habits
        )
    )


def get_completion_periods(habit):
    """Convert completion timestamps into unique calendar periods."""

    periods = set()

    for completion in habit.completions:
        completion_date = datetime.fromisoformat(completion).date()

        if habit.periodicity == "daily":
            periods.add(completion_date)

        elif habit.periodicity == "weekly":
            # Use Monday as the key so all completions in a week count once.
            week_start = completion_date - timedelta(
                days=completion_date.weekday()
            )
            periods.add(week_start)

    return sorted(periods)


def get_longest_streak(habit):
    """Calculate the longest consecutive completion streak."""

    periods = get_completion_periods(habit)

    if not periods:
        return 0

    longest_streak = 1
    current_streak = 1

    # Compare neighboring periods to find uninterrupted daily or weekly runs.
    for index in range(1, len(periods)):
        previous_period = periods[index - 1]
        current_period = periods[index]

        if habit.periodicity == "daily":
            expected_period = previous_period + timedelta(days=1)
        else:
            expected_period = previous_period + timedelta(weeks=1)

        if current_period == expected_period:
            current_streak += 1
        else:
            current_streak = 1

        longest_streak = max(longest_streak, current_streak)

    return longest_streak


def get_longest_streak_across_habits(habits):
    """Find the habit with the longest consecutive streak."""

    if not habits:
        return None

    return max(
        habits,
        key=get_longest_streak
    )


def get_longest_streak_for_habit(habits, habit_id):
    """Find the longest streak for a specific habit ID."""

    habit = next(
        (habit for habit in habits if habit.habit_id == habit_id),
        None
    )

    if habit is None:
        return None

    return get_longest_streak(habit)
