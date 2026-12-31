# Student Life OS 📚

**Study. Organize. Excel.**

A student-focused academic management application built with Python and Streamlit, designed to simplify attendance tracking, assignment management, and study planning — by a college student, for college students.

## ✨ Features

- **Dashboard:** View your academic overview, attendance metrics, upcoming deadlines and daily schedule.
- **Subject Management:** Add, edit and organize academic subjects.
- **Attendance Tracker:** Record lecture-wise attendance and monitor overall and subject-wise attendance percentages.
- **Assignment Manager:** Create assignments, track deadlines, update completion status and prevent duplicate entries.
- **Study Planner:** Schedule study sessions, track progress and manage completion status.
- **Academic Calendar:** View assignment deadlines and planned study sessions in a monthly calendar.
- **Settings:** Personalize your display name and view application and data information.
- **About:** Learn about the project's purpose, features and technology.

## 🌐 Live Demo

Try Student Life OS here:

🚀 https://student-life-osazurex.streamlit.app/

Explore the dashboard, manage subjects, track attendance,
organise assignments, and plan study sessions.


## 🛠️ Technology Stack

- Python
- Streamlit
- SQLite
- Git and GitHub

## 🚀 Getting Started

### Prerequisites

- Python installed on your computer
- Git installed
- A GitHub account

### 1. Clone the repository

```bash
git clone https://github.com/himanshi0621/Student-Life-OS.git
```

### 2. Open the project folder

```bash
cd Student-Life-OS
```

### 3. Create and activate a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📁 Project Structure

```text
Student-Life-OS/
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
└── .gitignore
```

The SQLite database file is created locally when the application runs and is excluded from Git tracking.

## 📌 Project Scope

### Version 1.0 — Initial Release

Version 1.0 is designed as a single-user academic management application. It focuses on organizing subjects, attendance, assignments and study sessions in one place.

### Version 2.0 — Planned Improvements

Future development may include:

- User registration and authentication
- Separate academic records for multiple users
- Improved data persistence and management
- Additional academic insights and enhancements

## ⚠️ Data Storage Note

The current application uses a local SQLite database. The database file is not included in the GitHub repository. For cloud deployment, the current version is intended as a demonstration; local database storage on a hosted app should not be treated as permanent storage for important academic records.

## 📸 Application Screenshots

### Dashboard
![Dashboard](screenshots/Dashboard.png)

### Calendar
![Calendar](screenshots/Calendar.png)

### Attendance
![Attendance](screenshots/AttendenceTracker.png)

### Assignments
![Assignments](screenshots/Assignments.png)

### Study Planner
![Study Planner](screenshots/StudyPlanner.png)


## 💜 Project Vision

Student Life OS aims to make academic organization simpler, more accessible and less stressful for college students.

**Built by a student, for students.**

