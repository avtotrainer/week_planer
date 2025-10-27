# გაკვეთილი 7 — სტატისტიკა: რამდენ საათს ვხარჯავ თითო ტიპზე?
import csv, os
from datetime import datetime
DATA = os.path.join(os.path.dirname(__file__), "data", "my_week.csv")
FMT = "%H:%M"
def duration_minutes(start, end):
    s = datetime.strptime(start, FMT)
    e = datetime.strptime(end, FMT)
    return int((e - s).total_seconds() // 60)
if not os.path.exists(DATA):
    print("ჯერ შექმენი/შეავსე my_week.csv vi-lesson_01_reminder_cli.py-ით.")
else:
    stats_type = {}
    stats_day = {}
    with open(DATA, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            mins = duration_minutes(row["start"], row["end"])
            typ = row["type"]
            day = row["day"]
            stats_type[typ] = stats_type.get(typ, 0) + mins
            stats_day[day] = stats_day.get(day, 0) + mins
    print("ტიპების მიხედვით (საათები):")
    for typ, mins in stats_type.items():
        print(f"{typ:10} -> {round(mins/60,2)} სთ")
    print("\nდღეების მიხედვით (საათები):")
    for day, mins in stats_day.items():
        print(f"{day:10} -> {round(mins/60,2)} სთ")
