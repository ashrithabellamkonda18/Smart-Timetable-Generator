
# Smart Timetable Generator
# N-Queens-Inspired Recursive Backtracking

DAYS = ["MON", "TUE", "WED", "THU", "FRI", "SAT"]

PERIODS = {
    "P1": 0,
    "P2": 1,
    "P3": 2,
    "P4": 3,
    "P5": 4,
    "P6": 5
}

TOTAL_PERIODS = 6


def create_empty_timetable():
    """Create an empty timetable for one section."""
    return {
        day: [""] * TOTAL_PERIODS
        for day in DAYS
    }


def get_section_key(entry):
    """Identify the semester and section."""
    return (
        entry["sem_type"],
        entry["semester"],
        entry["section"]
    )


def get_slot_order(entry):
    """Try the requested slot first, followed by other slots."""
    requested_day = entry["day"]
    requested_period = PERIODS[entry["period"]]

    slots = [(requested_day, requested_period)]

    for day in DAYS:
        for period in range(TOTAL_PERIODS):
            slot = (day, period)

            if slot not in slots:
                slots.append(slot)

    return slots


def is_safe(entry, day, period, timetables, teacher_slots):
    """Check whether assigning this entry creates a clash."""

    section_key = get_section_key(entry)

    # Check whether the section already has a class.
    if timetables[section_key][day][period] != "":
        return False

    # Check whether the same teacher is occupied elsewhere.
    teacher = entry["teacher"].strip().lower()

    if (teacher, day, period) in teacher_slots:
        return False

    return True


def solve_backtracking(
    entries,
    index,
    timetables,
    teacher_slots,
    assignments
):
    """Recursively allocate subjects using backtracking."""

    # All entries have been successfully allocated.
    if index == len(entries):
        return True

    entry = entries[index]

    section_key = get_section_key(entry)

    teacher = entry["teacher"].strip().lower()
    subject = entry["subject"]

    # Try the requested slot first, then alternatives.
    for day, period in get_slot_order(entry):

        if is_safe(
            entry,
            day,
            period,
            timetables,
            teacher_slots
        ):

            # Make the assignment.
            cell_text = f"{subject}\n{entry['teacher']}"

            timetables[section_key][day][period] = cell_text

            teacher_slots.add(
                (teacher, day, period)
            )

            assignments[index] = (day, period)

            # Recurse to allocate the next subject.
            if solve_backtracking(
                entries,
                index + 1,
                timetables,
                teacher_slots,
                assignments
            ):
                return True

            # Backtrack: undo the assignment.
            timetables[section_key][day][period] = ""

            teacher_slots.remove(
                (teacher, day, period)
            )

            assignments.pop(index, None)

    return False


def generate_timetable(faculty_list):

    if not faculty_list:
        return {}, ["Please add subject entries before generating."]

    # Create a separate timetable for every section.
    timetables = {}

    for entry in faculty_list:
        section_key = get_section_key(entry)

        if section_key not in timetables:
            timetables[section_key] = create_empty_timetable()

    teacher_slots = set()
    assignments = {}

    # Start recursive backtracking.
    success = solve_backtracking(
        faculty_list,
        0,
        timetables,
        teacher_slots,
        assignments
    )

    clashes = []

    if success:
        clashes.append(
            "SUCCESS: All subjects were allocated without "
            "section or faculty clashes."
        )
    else:
        clashes.append(
            "UNABLE TO GENERATE: No valid arrangement exists "
            "for all the given entries. Some constraints "
            "cannot be satisfied."
        )

    # Return separate timetables and the clash report.
    return timetables, clashes
