# Service Monitoring Officer (SMO) Shift Timetable Generator

This Python script automatically generates a **monthly shift timetable** for a team of 9 Service Monitoring Officers. It assigns morning and night shifts fairly, accounts for leave requests, and ensures night shift officers get a rest day the following day.

---

## Features

- Assigns **2 Morning (7AM–5PM)** and **2 Night (5PM–7AM)** shifts daily.
- Night shift officers automatically get the **next day as OFF**.
- Supports **manual leave range entries** (start and end date) for any officer.
- Generates a **clean Excel file** showing the daily schedule.
- Fair rotation ensures no officer is overworked.
- Works for **any month and year**.
- Works perfectly even if no officer is on leave.

---

## Requirements

- Python 3.7 or higher
- Python packages:
  - `pandas`
  - `openpyxl`

Install packages using pip:

```bash
pip install pandas openpyxl
```
