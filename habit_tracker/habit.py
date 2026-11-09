from datetime import datetime
from uuid import uuid4


class Habit:
    """Represent an individual habit and its completion history."""

    def __init__(self, description, periodicity, habit_id=None, created_at=None, completions=None):
        """Initialise a habit with its basic information."""

        if not description.strip():
            raise ValueError("Habit description cannot be empty.")

        if periodicity not in ("daily", "weekly"):
            raise ValueError("Periodicity must be 'daily' or 'weekly'.")

        self.habit_id = habit_id or str(uuid4())
        self.description = description.strip()
        self.periodicity = periodicity
        self.created_at = created_at or datetime.now().isoformat()
        self.completions = completions if completions is not None else []

    def complete(self):
        """Record the current date and time as a habit completion."""

        completion_time = datetime.now().isoformat()
        self.completions.append(completion_time)
        return completion_time

    def to_dict(self):
        """Convert the habit into a dictionary for JSON storage."""

        return {
            "habit_id": self.habit_id,
            "description": self.description,
            "periodicity": self.periodicity,
            "created_at": self.created_at,
            "completions": self.completions
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Habit object from a dictionary."""

        return cls(
            description=data["description"],
            periodicity=data["periodicity"],
            habit_id=data["habit_id"],
            created_at=data["created_at"],
            completions=data["completions"]
        )

    def __str__(self):
        """Return a readable description of the habit."""

        return (
            f"{self.description} "
            f"({self.periodicity}) - "
            f"{len(self.completions)} completion(s)"
        )
