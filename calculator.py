import json
import os

DATA_FILE = "semesters_data.json"

GRADE_POINTS = {
    "S": 10,
    "A": 9,
    "B": 8,
    "C": 7,
    "D": 6,
    "E": 5,
    "F": 0,
    "N": 0,
}


def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def calculate_semester_gpa(courses):
    total_credits = sum(course["credits"] for course in courses)
    if total_credits == 0:
        return 0.0
    weighted_points = sum(
        GRADE_POINTS[course["grade"]] * course["credits"] for course in courses
    )
    return round(weighted_points / total_credits, 2)


def calculate_overall_cgpa(data):
    total_credits = 0
    total_weighted_points = 0
    for courses in data.values():
        for course in courses:
            total_credits += course["credits"]
            total_weighted_points += GRADE_POINTS[course["grade"]] * course["credits"]
    if total_credits == 0:
        return 0.0, 0
    return round(total_weighted_points / total_credits, 2), total_credits


def required_gpa_for_target(current_cgpa, completed_credits, next_credits, target_cgpa):
    if next_credits <= 0:
        return 0.0
    needed_total_points = target_cgpa * (completed_credits + next_credits)
    current_points = current_cgpa * completed_credits
    return round((needed_total_points - current_points) / next_credits, 2)