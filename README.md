# Habit Tracking Application

## 1. Project Overview

The Habit Tracking Application is a Python-based command-line program developed as part of the IU course assignment **DLBDSOOFPP01 – Object-Oriented and Functional Programming with Python**.

The application allows users to create, manage, and track daily and weekly habits. It records habit completion dates, calculates consecutive completion streaks, and stores information between sessions using JSON file storage.

The project demonstrates object-oriented programming (OOP), functional programming concepts, file handling, data persistence, and unit testing in Python.

## 2. Features

- Create new habits with a description and periodicity.
- Support for daily and weekly habits.
- View all currently tracked habits.
- Complete habits and record their completion timestamps.
- Delete existing habits.
- Filter habits by daily or weekly periodicity.
- Calculate the longest consecutive streak across all habits.
- Calculate the longest streak for an individual habit.
- Automatically load and save habit data using JSON.
- Five predefined habits with four weeks of example tracking data.
- Input validation for habit descriptions and periodicities.
- Unit tests for the main application components.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| Object-Oriented Programming | Organising habits and application management |
| Functional Programming | Filtering and analysing habit data |
| JSON | Persistent storage of habit information |
| unittest | Automated testing |
| Visual Studio Code | Development environment |
| Git and GitHub | Version control and project hosting |
| Anaconda | Python environment management |

## 4. Project Structure

```text
HabitTrackingApp/
│
├── data/
│   └── habits.json
│
├── habit_tracker/
│   ├── __init__.py
│   ├── habit.py
│   ├── habit_manager.py
│   ├── analytics.py
│   ├── seed_data.py
│   └── storage.py
│
├── tests/
│   ├── __init__.py
│   ├── test_habit.py
│   ├── test_habit_manager.py
│   ├── test_analytics.py
│   ├── test_seed_data.py
│   └── test_storage.py
│
├── main.py
└── README.md
```

### Main Components

**habit.py**

Contains the `Habit` class. It represents an individual habit and stores its unique ID, description, periodicity, creation timestamp, and completion history.

**habit_manager.py**

Contains the `HabitManager` class. It manages habit creation, deletion, completion, retrieval, and saving.

**analytics.py**

Contains the functions responsible for analysing habit data, including filtering by periodicity and calculating the longest consecutive streaks.

**seed_data.py**

Creates five predefined habits with four weeks of example completion data. These examples are used to demonstrate the application's tracking and analytics functionality.

**storage.py**

Handles JSON file storage. It saves habit information and reconstructs Habit objects when data is loaded.

**main.py**

Contains the command-line interface through which users interact with the application.

**tests/**

Contains automated unit tests for the habit model, habit manager, analytics, predefined data, and storage functionality.

## 5. Installation

### Requirements

- Python 3.12 or later.
- Visual Studio Code or another Python-compatible editor.
- Git (optional, for cloning the repository).

### Clone the Repository

```powershell
git clone https://github.com/BlackJack0p/HabitTrackingApp
```

Navigate into the project directory:

```powershell
cd HabitTrackingApp
```

### Create a Conda Environment

```powershell
conda create -n habit-tracker python=3.12
```

Activate the environment:

```powershell
conda activate habit-tracker
```

No additional Python packages are required because the application uses Python's standard library.

## 6. Running the Application

From the project root directory, run:

```powershell
python main.py
```

The application displays the following menu:

```text
========== HABIT TRACKER ==========
1. View all habits
2. Create a new habit
3. Complete a habit
4. Delete a habit
5. View habits by periodicity
6. View longest streak across all habits
7. View longest streak for a specific habit
8. Exit
===================================
```

Select an option by entering its corresponding number.

### Available Operations

1. **View all habits:** Displays all currently tracked habits and their completion counts.
2. **Create a new habit:** Creates a habit with a description and either daily or weekly periodicity.
3. **Complete a habit:** Records a completion timestamp for the selected habit.
4. **Delete a habit:** Removes a habit using its unique ID.
5. **View habits by periodicity:** Displays habits matching the selected daily or weekly periodicity.
6. **Longest streak across all habits:** Identifies the habit with the longest consecutive completion streak.
7. **Longest streak for a specific habit:** Calculates the longest streak for a selected habit.
8. **Exit:** Closes the application.

## 7. Habit Tracking and Streak Calculation

Each habit has a defined periodicity:

- **Daily:** A completion is recorded for a calendar day.
- **Weekly:** A completion is recorded for a calendar week, with Monday as the beginning of the week.

The application uses completion timestamps to identify the periods in which habits were completed.

A streak represents consecutive periods in which a habit has at least one recorded completion. Missing a daily period or weekly period breaks the consecutive streak.

Multiple completions within the same period count as one completed period when calculating streaks.

## 8. Predefined Habits

The application initially creates five predefined habits when no habit records are available.

| Habit | Periodicity |
|---|---|
| Morning exercise | Daily |
| Read for 20 minutes | Daily |
| Drink enough water | Daily |
| Weekly planning | Weekly |
| Coding practice | Weekly |

Each predefined habit includes four weeks of example tracking data, allowing users to test the analytics functionality immediately.

## 9. Data Storage

Habit information is stored in:

```text
data/habits.json
```

The application uses Python's built-in `json` module to save and load habit information.

Each habit contains:

- Unique habit ID.
- Description.
- Periodicity.
- Creation timestamp.
- Completion history.

Changes are saved automatically when habits are created, completed, or deleted. This allows the application to retain information between sessions.

## 10. Unit Testing

The application uses Python's built-in `unittest` framework.

To execute all tests, run:

```powershell
python -m unittest discover -s tests -v
```

The test suite covers:

- Habit creation and validation.
- Daily and weekly periodicities.
- Completion recording.
- Conversion between Habit objects and dictionaries.
- Habit creation, retrieval, completion, and deletion.
- Filtering habits by periodicity.
- Daily and weekly streak calculations.
- Longest streak calculations.
- Predefined habit data.
- JSON saving and loading.

**Latest test result:**

```text
Ran 32 tests

OK
```

All 32 tests passed during the latest test run.

## 11. Programming Concepts Demonstrated

### Object-Oriented Programming

The project uses classes to represent and manage habits. The `Habit` class encapsulates habit information and related behaviour, while the `HabitManager` class manages the collection of habits.

### Functional Programming

The analytics module uses functions, `filter()`, `lambda` expressions, `map`-style data processing where appropriate, and Python's built-in `max()` and `next()` functions to analyse habit information.

### File Handling

JSON file handling allows habit data to be saved and loaded between application sessions.

### Unit Testing

Automated tests verify that the main components behave as expected and help identify errors during development.

## 12. Limitations and Future Improvements

Possible future improvements include:

- Adding a graphical user interface.
- Supporting monthly habit tracking.
- Providing visual progress reports and charts.
- Adding reminders and notifications.
- Improving the display of current streaks and missed periods.
- Supporting multiple users and individual profiles.

## 13. Author

Developed as part of the IU course assignment:

**DLBDSOOFPP01 – Object-Oriented and Functional Programming with Python**

**Project:** Habit Tracking Application
