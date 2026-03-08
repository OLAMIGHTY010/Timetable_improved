import pandas as pd
from datetime import datetime, timedelta
import calendar

# =====================================================
# CONFIGURATION
# =====================================================

officers = [
    "Officer_1", "Officer_2", "Officer_3",
    "Officer_4", "Officer_5", "Officer_6",
    "Officer_7", "Officer_8", "Officer_9"
]

# each value may be a single date or a start/end pair (inclusive)
leave_schedule = {"Officer_5": ["2026-03-10", "2026-03-19"]
}

YEAR = 2026
MONTH = 3

# =====================================================
# SETUP
# =====================================================

days_in_month = calendar.monthrange(YEAR, MONTH)[1]
dates = [datetime(YEAR, MONTH, day) for day in range(1, days_in_month + 1)]

# expand ranges into individual dates
leave_dates = {}
for officer, dates_list in leave_schedule.items():
    if not dates_list:
        continue
    if len(dates_list) == 1:
        leave_dates[officer] = {datetime.strptime(dates_list[0], "%Y-%m-%d").date()}
    else:
        start = datetime.strptime(dates_list[0], "%Y-%m-%d").date()
        end = datetime.strptime(dates_list[1], "%Y-%m-%d").date()
        if end < start:
            start, end = end, start
        span = {start + timedelta(days=i) for i in range((end - start).days + 1)}
        leave_dates[officer] = span


forced_off = {officer: set() for officer in officers}

shift_count = {
    officer: {"Morning": 0, "Night": 0}
    for officer in officers
}

daily_schedule = []

# =====================================================
# GENERATE TIMETABLE
# =====================================================

for current_date in dates:
    date_only = current_date.date()

    unavailable = set()

    for officer in officers:
        if officer in leave_dates and date_only in leave_dates[officer]:
            unavailable.add(officer)

        if date_only in forced_off[officer]:
            unavailable.add(officer)

    available = [o for o in officers if o not in unavailable]

    if len(available) < 4:
        raise Exception(f"Not enough officers available on {date_only}")

    # Fairness sorting i.e prioritize those with fewer shifts
    available.sort(key=lambda o: shift_count[o]["Morning"] + shift_count[o]["Night"])

    morning_shift = available[:2]
    night_shift = available[2:4]

    # Update counts OF FOR FAIRNESS
    for officer in morning_shift:
        shift_count[officer]["Morning"] += 1

    for officer in night_shift:
        shift_count[officer]["Night"] += 1
        next_day = date_only + timedelta(days=1)
        if next_day.month == MONTH:
            forced_off[officer].add(next_day)

    daily_schedule.append({
        "Date": date_only.strftime("%d-%b-%Y"),
        "Morning Shift (7AM-5PM)": ", ".join(morning_shift),
        "Night Shift (5PM-7AM)": ", ".join(night_shift)
    })

# =====================================================
# EXPORTING TO EXCEL
# =====================================================

# Daily schedule sheet
df_schedule = pd.DataFrame(daily_schedule)

# officier summary sheet
summary_data = []
for officer, counts in shift_count.items():
    summary_data.append({
        "Officer": officer,
        "Morning Shifts": counts["Morning"],
        "Night Shifts": counts["Night"]
    })

df_summary = pd.DataFrame(summary_data)

file_name = f"SMO_Daily_Timetable_{YEAR}_{MONTH}.xlsx"

# ExcelWriter is used to save multiple sheets
with pd.ExcelWriter(file_name, engine="xlsxwriter") as writer:
    df_schedule.to_excel(writer, index=False, sheet_name="Daily Schedule")
    df_summary.to_excel(writer, index=False, sheet_name="Shift Summary")

print("====================================")
print(" Timetable Generated Successfully ")
print("====================================")
print(f"Saved as: {file_name}")
