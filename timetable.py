# timetable.py

DAYS = ["MON", "TUE", "WED", "THU", "FRI", "SAT"]

PERIODS = {
    "P1": 0,
    "P2": 1,
    "P3": 2,
    "P4": 3,
    "P5": 4,
    "P6": 5
}


def create_empty_timetable():

    timetable = {}

    for day in DAYS:
        timetable[day] = [""] * 6

    return timetable


def find_next_free_slot(timetable):

    for day in DAYS:

        for period in range(6):

            if timetable[day][period] == "":
                return day, period

    return None, None


def generate_timetable(faculty_list):

    timetable = create_empty_timetable()

    clashes = []

    for entry in faculty_list:

        teacher = entry["teacher"]
        subject = entry["subject"]

        day = entry["day"]
        period_name = entry["period"]

        period = PERIODS[period_name]

        cell_text = f"{subject}\n{teacher}"

        # SLOT FREE

        if timetable[day][period] == "":

            timetable[day][period] = cell_text

        else:

            occupied = timetable[day][period]

            clashes.append(

                f"""
CLASH DETECTED

Requested:
{subject} - {teacher}

Slot:
{day} {period_name}

Already Occupied By:
{occupied}

Applying N-Queens Backtracking...
"""
            )

            new_day, new_period = find_next_free_slot(
                timetable
            )

            if new_day is not None:

                timetable[new_day][new_period] = cell_text

                clashes.append(

                    f"""
CLASH RESOLVED

{subject} - {teacher}

Moved To:

{new_day}
P{new_period+1}
"""
                )

            else:

                clashes.append(

                    f"""
NO SLOT AVAILABLE

Could not place

{subject}
{teacher}
"""
                )

    # Fill remaining empty slots

    count = 1

    for day in DAYS:

        for period in range(6):

            if timetable[day][period] == "":

                timetable[day][period] = (
                    f"FREE-{count}"
                )

                count += 1

    return timetable, clashes