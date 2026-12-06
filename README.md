# 🎓 Smart Timetable Generator Using N-Queens-Inspired Backtracking

An intelligent web-based academic timetable generator that uses recursive backtracking and constraint checking to allocate subjects while avoiding faculty and section scheduling clashes.

## 📌 Project Overview

Creating academic timetables manually can be time-consuming and may result in faculty scheduling conflicts.

The Smart Timetable Generator addresses this problem using a recursive constraint-based backtracking approach inspired by the N-Queens problem.

The application allows users to enter subject, faculty, semester, section, and preferred time-slot details. It then generates separate timetables for each section while checking scheduling constraints.

## 🎯 Objectives

- Automate academic timetable generation.
- Prevent two subjects from occupying the same slot in one section.
- Prevent a faculty member from teaching two sections simultaneously.
- Use recursive backtracking to explore alternative time slots.
- Generate separate timetables for different semesters and sections.
- Provide a simple and interactive web interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming logic |
| Flask | Web application framework |
| HTML | Application structure |
| CSS | User interface styling |
| Jinja2 | Dynamic timetable rendering |
| Recursive Backtracking | Timetable allocation algorithm |

## ⚙️ How the System Works

### 1. Input Collection

The user enters:

- Semester type (Odd/Even)
- Semester number
- Section
- Faculty name
- Subject name
- Preferred day
- Preferred period

### 2. Timetable Initialization

The system creates a separate timetable for every semester and section.

Each timetable contains six days (Monday to Saturday) and six periods per day.

### 3. Constraint Checking

Before allocating a subject, the algorithm checks:

- Whether the selected section already has a class in that slot.
- Whether the faculty member is already assigned to another section at the same time.

### 4. Recursive Backtracking

The algorithm first tries the requested day and period.

If the slot is unavailable, it explores alternative slots.

It follows the backtracking process:

1. Try a possible time slot.
2. Check scheduling constraints.
3. Assign the subject if the slot is valid.
4. Recursively process the next subject.
5. Undo the previous assignment if a valid complete schedule cannot be found.
6. Try another available slot.

### 5. Timetable Generation

After successful allocation, the application displays separate timetables for each semester and section.

A scheduling report indicates whether all entries were allocated successfully.

## 🧠 Algorithm Used

**N-Queens-Inspired Recursive Backtracking**

The classical N-Queens problem demonstrates how recursive backtracking explores possible arrangements while rejecting invalid placements.

This project adapts that problem-solving approach to academic scheduling.

Instead of using chessboard diagonal constraints, the application checks real timetable constraints such as section occupancy and faculty availability.

## 📁 Project Structure

```text
SmartTimeTable/
│
├── app.py
├── timetable.py
├── timetable_backup.py
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── screenshots/
    ├── dashboard.png
    ├── clash-detected.png
    └── generated-timetable.png
```

## 🚀 Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/ashrithabellamkonda18/Smart-Timetable-Generator.git
```

### Step 2: Navigate to the project folder

```bash
cd Smart-Timetable-Generator
```

### Step 3: Install Flask

```bash
pip install flask
```

### Step 4: Run the application

```bash
python app.py
```

### Step 5: Open the application

Visit:

```text
http://127.0.0.1:5000/
```

## ✨ Key Features

- Simple web-based interface.
- Dynamic faculty and subject entry management.
- Separate timetable generation for multiple sections.
- Recursive backtracking for alternative slot allocation.
- Faculty clash detection across sections.
- Section-level period conflict prevention.
- Scheduling success and failure reports.

## ⚠️ Current Limitations

- Each subject entry represents one class in the generated timetable.
- The system supports six periods per day and six working days.
- Consecutive lecture periods and laboratory scheduling are not implemented.
- Lunch breaks and faculty-specific unavailable periods are not modelled.
- The system does not currently optimize subject distribution or timetable balance.
- If no valid arrangement exists, the system reports that a complete schedule could not be generated.

## 🔮 Future Enhancements

- Add classroom availability and room allocation.
- Support consecutive periods and laboratory sessions.
- Introduce faculty availability constraints.
- Improve timetable balance and subject distribution.
- Add downloadable PDF and Excel timetables.
- Introduce timetable analytics and performance evaluation.

## 👩‍💻 Project Goal

The goal of this project is to demonstrate how recursive backtracking and constraint satisfaction can be applied to a practical academic scheduling problem through an interactive web application.
