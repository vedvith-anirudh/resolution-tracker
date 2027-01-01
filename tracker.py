# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan: I will first work on each level, then at the  end at some bonus material. I will make sure to run checks between each level and commit.
#

from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    days_done_amount = 0
    dates_checkin = []
    for date, res in checkins:
        if res.lower() == resolution:
            if date not in dates_checkin:
                dates_checkin.append(date)
                days_done_amount += 1
            
    return days_done_amount

# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    dates = sorted({
        date.fromisoformat(day)
        for day, activity in checkins
        if activity == resolution
    })

    if not dates:
        return (0, 0)

    longest = 1
    streak = 1

    for i in range(1, len(dates)):
        if dates[i] == dates[i - 1] + timedelta(days=1):
            streak += 1
        else:
            streak = 1

        longest = max(longest, streak)

    current = 0
    target = date.fromisoformat(today)

    if target not in dates:
        target -= timedelta(days=1)

    date_set = set(dates)

    while target in date_set:
        current += 1
        target -= timedelta(days=1)

    return (longest, current)

# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    return None


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    return None


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
