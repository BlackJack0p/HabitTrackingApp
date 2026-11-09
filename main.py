from habit_tracker.habit_manager import HabitManager
from habit_tracker.seed_data import create_predefined_habits
from habit_tracker.analytics import (
    get_habits_by_periodicity,
    get_longest_streak,
    get_longest_streak_across_habits,
    get_longest_streak_for_habit
)
from habit_tracker.storage import DATA_FILE, save_habits


def display_habits(habits):
    """Display a list of habits."""

    if not habits:
        print("\nNo habits found.")
        return

    print("\n--- Your Habits ---")

    for index, habit in enumerate(habits, start=1):
        print(f"{index}. {habit}")
        print(f"   ID: {habit.habit_id}")


def display_menu():
    """Display the main application menu."""

    print("\n========== HABIT TRACKER ==========")
    print("1. View all habits")
    print("2. Create a new habit")
    print("3. Complete a habit")
    print("4. Delete a habit")
    print("5. View habits by periodicity")
    print("6. View longest streak across all habits")
    print("7. View longest streak for a specific habit")
    print("8. Exit")
    print("===================================")


def main():
    """Run the Habit Tracking Application."""

    manager = HabitManager()

    # Add predefined habits only when the storage file is missing or empty.
    if not DATA_FILE.exists() or not DATA_FILE.read_text(
        encoding="utf-8"
    ).strip():

        manager.habits.extend(create_predefined_habits())
        save_habits(manager.habits)

        print("\nFive predefined habits have been added.")

    print("\nWelcome to the Habit Tracking Application!")

    while True:
        display_menu()

        choice = input("\nSelect an option (1-8): ").strip()

        if choice == "1":
            display_habits(manager.get_all_habits())

        elif choice == "2":
            description = input("Enter habit description: ").strip()
            periodicity = input(
                "Enter periodicity (daily/weekly): "
            ).strip().lower()

            try:
                habit = manager.add_habit(
                    description,
                    periodicity
                )
                print(f"\nHabit '{habit.description}' created successfully.")

            except ValueError as error:
                print(f"\nError: {error}")

        elif choice == "3":
            display_habits(manager.get_all_habits())

            habit_id = input(
                "\nEnter the ID of the habit to complete: "
            ).strip()

            if manager.complete_habit(habit_id):
                print("\nHabit completed successfully.")
            else:
                print("\nHabit not found.")

        elif choice == "4":
            display_habits(manager.get_all_habits())

            habit_id = input(
                "\nEnter the ID of the habit to delete: "
            ).strip()

            if manager.delete_habit(habit_id):
                print("\nHabit deleted successfully.")
            else:
                print("\nHabit not found.")

        elif choice == "5":
            periodicity = input(
                "Enter periodicity (daily/weekly): "
            ).strip().lower()

            if periodicity not in ("daily", "weekly"):
                print("\nInvalid periodicity.")
                continue

            habits = get_habits_by_periodicity(
                manager.get_all_habits(),
                periodicity
            )

            display_habits(habits)

        elif choice == "6":
            habit = get_longest_streak_across_habits(
                manager.get_all_habits()
            )

            if habit is None:
                print("\nNo habits available.")
            else:
                streak = get_longest_streak(habit)
                print(
                    f"\nLongest streak: {streak} period(s)"
                    f"\nHabit: {habit.description}"
                )

        elif choice == "7":
            display_habits(manager.get_all_habits())

            habit_id = input(
                "\nEnter the ID of the habit: "
            ).strip()

            streak = get_longest_streak_for_habit(
                manager.get_all_habits(),
                habit_id
            )

            if streak is None:
                print("\nHabit not found.")
            else:
                print(f"\nLongest streak: {streak} period(s).")

        elif choice == "8":
            print("\nThank you for using Habit Tracker!")
            break

        else:
            print("\nInvalid option. Please select 1-8.")


if __name__ == "__main__":
    main()
