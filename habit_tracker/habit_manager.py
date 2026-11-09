from habit_tracker.habit import Habit
from habit_tracker.storage import load_habits, save_habits


class HabitManager:
    """Manage habit creation, deletion, completion and storage."""

    def __init__(self):
        """Load existing habits when the manager is created."""

        self.habits = load_habits()

    def add_habit(self, description, periodicity):
        """Create a new habit and save it."""

        habit = Habit(description, periodicity)
        self.habits.append(habit)

        save_habits(self.habits)

        return habit

    def delete_habit(self, habit_id):
        """Delete a habit using its unique ID."""

        for habit in self.habits:
            if habit.habit_id == habit_id:
                self.habits.remove(habit)
                save_habits(self.habits)
                return True

        return False

    def get_all_habits(self):
        """Return all currently stored habits."""

        return self.habits

    def get_habit(self, habit_id):
        """Find and return a habit using its unique ID."""

        for habit in self.habits:
            if habit.habit_id == habit_id:
                return habit

        return None

    def complete_habit(self, habit_id):
        """Record a completion for the selected habit."""

        habit = self.get_habit(habit_id)

        if habit is None:
            return False

        habit.complete()
        save_habits(self.habits)

        return True
