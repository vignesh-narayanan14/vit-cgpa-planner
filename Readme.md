# VIT FFCS & CGPA Target Planner

A simple command-line tool I built in Python to keep track of my VIT semester GPAs, check my overall CGPA, and figure out what GPA I need next semester to hit my target.

## What it does

- **Calculate Semester GPA:** Log your courses, credits, and VIT grades (`S`, `A`, `B`, `C`, `D`, `E`, `F`, `N`) to get your GPA for any semester, or update an existing one.
- **View Full Summary:** See all your saved semesters, individual course grades, total credits earned, and cumulative CGPA in one place.
- **Target CGPA Simulator:** Plug in how many credits you're taking next semester and your target CGPA to see the exact GPA you need to pull off.
- **Saves Locally:** Stores everything automatically in a local `semesters_data.json` file so your grades stay saved between runs.

## Files in this repo

```text
vit-cgpa-planner/
├── main.py          # Menu interface and input checks
├── calculator.py    # GPA/CGPA calculations and JSON save/load logic
└── .gitignore       # Keeps local grade data and cache files off GitHub
```