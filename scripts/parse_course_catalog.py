# using the exported csv of course 2026-2027 catalog data from the stevens website
# this script is to parse through the course catalog data, clean it, organize it, and save the courses as JSON for front-end use

import csv
import json
from pathlib import Path

course_catalog = Path("data/raw/courses-report.2026-12-08.csv")
course_catalog_json = Path("data/clean/course_catalog.json")


def clean(value):
    # remove spaces from the beginning and end
    return (value or "").strip()


def parse_credits(credits_str, row):
    # convert the credits to float
    credits = clean(credits_str)
    if not credits: return None
    if credits in ("", "-"): return None

    try:
        return float(credits)
    except ValueError:
        raise Exception("Invalid credits value", row)


# open and read the course catalog csv
courses = []
with course_catalog.open(encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    columns = {
        "Course Title",
        "Course Description",
        "Credits",
        "Maximum Credits",
        "Academic Level",
        "Periods Typically Offered",
        "Student Eligibility Rule",
        "Subject code",
        "Course Number",
    }

    missing_columns = columns - set(reader.fieldnames or [])
    if missing_columns:
        raise Exception("Missing CSV columns: ", missing_columns)

    for row_number, row in enumerate(reader, start=2):
        # ignore empty rows
        if not any(clean(value) for value in row.values()): continue

        # read and validate the main fields
        subject = clean(row["Subject code"]).upper() # uppercase course code
        number = clean(row["Course Number"])
        title = clean(row["Course Title"])

        if not subject or not number or not title:
            raise Exception("Missing subject, course number, or title")

        # create a course
        courses.append({
            "course_code": f"{subject} {number}",
            "subject": subject,
            "course_number": number,
            "title": title,
            "description": clean(row["Course Description"]),
            "credits": parse_credits(row["Credits"],  row_number),
            "maximum_credits": parse_credits(row["Maximum Credits"], row_number),
            "academic_level": clean(row["Academic Level"]),
            "typically_offered": clean(row["Periods Typically Offered"]),
            "eligibility_rule": clean(row["Student Eligibility Rule"]),
        })

# save the json
course_catalog_json.parent.mkdir(exist_ok=True)

with course_catalog_json.open("w", encoding="utf-8") as file:
    json.dump(courses, file, indent=2, ensure_ascii=False, allow_nan=False)

print("Saved course_catalog.json")