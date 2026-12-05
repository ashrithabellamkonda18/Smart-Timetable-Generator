# 🎓 Smart Timetable Generator

A web-based academic timetable management system developed using **Python, Flask, HTML, and CSS**. The application allows users to enter faculty and subject details, generate a weekly timetable, identify scheduling clashes, and reassign entries to available time slots.

## 🌟 Project Overview

Creating academic timetables manually can be time-consuming and may result in scheduling conflicts.

The Smart Timetable Generator simplifies this process by providing a web interface to enter faculty information and automatically arrange entries into a weekly timetable.

## ✨ Features

- **Faculty Entry:** Add semester type, semester, section, teacher, subject, day, and period.
- **Automatic Timetable Generation:** Generate a weekly timetable from the entered information.
- **Clash Detection:** Identify when a requested timetable slot is already occupied.
- **Clash Reallocation:** Attempt to move conflicting entries to the next available slot.
- **Entry Management:** Delete individual entries.
- **Clear Timetable:** Remove all currently entered faculty records.
- **Weekly View:** Display the timetable across six days and six periods.
## 📸 Application Screenshots

### 1. Dashboard and Faculty Entries
![Dashboard](screenshots/dashboard.png)

### 2. Generated Timetable
![Generated Timetable](screenshots/generated-timetable.png)

### 3. Clash Detection and Resolution
![Clash Detection](screenshots/clash-detected.png)

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Flask | Backend web framework |
| HTML | Web page structure |
| CSS | User interface styling |

## 📂 Project Structure

```text
Smart-Timetable-Generator/
│
├── app.py
├── timetable.py
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── .gitignore
└── README.md
```

## 🧠 Timetable Generation Logic

The current implementation uses a sequential slot-allocation approach.

1. An empty timetable is initialized for six days and six periods.
2. Faculty and subject entries are processed one by one.
3. The requested day and period are checked.
4. If the slot is free, the entry is assigned.
5. If the slot is occupied, a clash is recorded.
6. The system searches for the next available slot and attempts to reassign the entry.
7. Remaining empty slots are labelled as free periods.

**Note:** The current Python implementation uses first-free-slot allocation for reallocation. It does not implement actual N-Queens backtracking.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ashrithabellamkonda18/Smart-Timetable-Generator.git
```

### 2. Navigate to the project directory

```bash
cd Smart-Timetable-Generator
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Flask

```bash
pip install Flask
```

### 6. Run the application

```bash
python app.py
```

### 7. Open the application

Visit:

```text
http://127.0.0.1:5000/
```

## 📅 Timetable Configuration

The current timetable supports:

- **Days:** Monday to Saturday
- **Periods:** P1 to P6
- **Entries:** Faculty and subject assignments
- **Clash Handling:** Detection and attempted reallocation to a free slot

## ⚠️ Current Limitations

- Timetable entries are stored in application memory and are not permanently saved.
- The current scheduler uses a simple first-free-slot strategy.
- Advanced optimization and persistent database storage are not implemented.

## 🚀 Future Enhancements

- Implement actual constraint-based scheduling.
- Add database integration for permanent storage.
- Introduce faculty availability management.
- Improve timetable optimization.
- Add PDF and Excel timetable exports.
- Develop an enhanced administrative dashboard.

## 👩‍💻 Project Information

**Project:** Smart Timetable Generator  
**Domain:** Web Development and Academic Scheduling  
**Backend:** Python and Flask  
**Frontend:** HTML and CSS

---

*Developed to simplify academic timetable creation and reduce manual scheduling effort.*