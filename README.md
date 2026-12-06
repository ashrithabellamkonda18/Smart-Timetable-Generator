# 🎓 Smart Timetable Generator Using N-Queens

A web-based academic timetable generator built using Python and Flask. The application allows users to enter faculty and subject allocations and generates a weekly timetable while detecting scheduling clashes.

## 📌 Project Overview

Creating academic timetables manually can be time-consuming and may lead to scheduling conflicts.

The Smart Timetable Generator provides a simple web-based solution for managing subject allocations and generating timetables.

Users can enter faculty names, subjects, preferred days, periods, semesters, and sections. The application checks occupied slots and attempts to allocate conflicting entries to another available slot.

## 🎯 Objectives

- Simplify academic timetable generation.
- Allow users to add and manage faculty entries.
- Detect timetable slot conflicts.
- Allocate conflicting entries to available periods.
- Display a weekly timetable through a web interface.
- Provide a report of detected and resolved clashes.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Flask | Web framework |
| HTML | Webpage structure |
| CSS | User interface styling |
| Jinja2 | Dynamic webpage rendering |

## ⚙️ How the System Works

### 1. Input Collection

Users provide:
- Semester type (Odd/Even)
- Semester number
- Section
- Faculty name
- Subject name
- Preferred day
- Preferred period

### 2. Timetable Initialization

The application creates an empty weekly timetable containing six working days and six periods per day.

### 3. Clash Detection

Before assigning a subject, the application checks whether the requested slot is already occupied.

### 4. Alternative Slot Allocation

If the requested slot is occupied, the application searches for the next available slot and attempts to place the subject there.

If no slot is available, it reports that the subject could not be allocated.

### 5. Timetable Display

The generated timetable and clash report are displayed on the webpage.

## 🧠 Current Scheduling Approach

The current Python implementation uses sequential allocation with a first-free-slot fallback.

Although the project is inspired by the N-Queens scheduling concept, the current Flask implementation does not yet contain the classical N-Queens recursive backtracking algorithm.

## 📁 Project Structure

```text
SmartTimeTable/
│
├── app.py
├── timetable.py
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

### Step 5: Open in your browser

```text
http://127.0.0.1:5000/
```

## ✨ Key Features

- Simple and interactive web interface.
- Faculty and subject entry management.
- Preferred day and period selection.
- Automatic clash detection.
- Alternative slot allocation.
- Clash resolution reports.
- Weekly timetable generation.
- Delete individual entries and clear all entries.

## ⚠️ Current Limitations

- The current implementation uses sequential allocation rather than recursive backtracking.
- Semester and section information is collected but is not used to generate separate timetables.
- Faculty availability across multiple sections is not globally checked.
- The system does not support consecutive lecture periods or laboratory scheduling.
- Timetable optimization and balanced subject distribution are not implemented.

## 🔮 Future Enhancements

- Implement recursive backtracking inspired by the N-Queens algorithm.
- Generate separate timetables for multiple sections.
- Add faculty availability constraints.
- Introduce classroom and laboratory allocation.
- Support consecutive periods and break schedules.
- Add PDF and Excel timetable downloads.
- Improve timetable optimization and analytics.

## 👩‍💻 Project Goal

The project aims to simplify academic timetable management and demonstrate how automated scheduling techniques can help reduce manual effort and scheduling conflicts.
