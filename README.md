# Student Management System

A menu-driven Student Management System built using **Python and SQLite**. The application allows users to manage student records through basic CRUD (Create, Read, Update, Delete) operations.

## Features

- Add new student records.
- Search for a student using their ID.
- Update student marks.
- Delete student records.
- Display all student records.
- Validate student IDs and marks.
- Prevent duplicate student IDs.
- Store records persistently using SQLite.

## Technologies Used

- **Language:** Python
- **Database:** SQLite
- **Database Library:** Python `sqlite3` module
- **Version Control:** Git and GitHub

## Project Structure

```text
student-management-system/
│
├── main.py          # Main application and menu
├── storage.py       # SQLite database operations
├── operations.py    # Earlier list-based implementation
└── .gitignore       # Excludes unnecessary files
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Muzammil-srec/student-management-system.git
```

### 2. Navigate to the project directory

```bash
cd student-management-system
```

### 3. Run the application

```bash
python main.py
```

The application initializes the SQLite database automatically when it starts.

## Database

The application uses SQLite to store student records in a `students` table.

| Column | Data Type | Description |
|---|---|---|
| id | TEXT | Student ID (Primary Key) |
| name | TEXT | Student name |
| marks | REAL | Student marks |

## Learning Outcomes

Through this project, I practised:

- Python functions and modular programming.
- Object-oriented programming fundamentals.
- SQLite database integration.
- SQL CRUD operations.
- Input validation and exception handling.
- Git and GitHub version control.

## Author

**Kalva Shaik Mohammad Muzammil**

GitHub: [Muzammil-srec](https://github.com/Muzammil-srec)

---

*This project was developed as a hands-on exercise to strengthen my Python programming and database management skills.*
