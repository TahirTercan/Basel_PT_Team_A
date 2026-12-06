# constants (for all User stories)
# 1 ECTS = 30 hours of work
HOURS_PER_ECTS = 30
# there are 14 weeks in a semester for self study
WEEKS_FOR_SELF_STUDY = 14
# there are 13 weeks on lectures in a semester = class hours * 13
WEEKS_FOR_LECTURES = 13
# experience level: reduction of the self-study hours
REDUCTION_BY_LEVEL = {1: 0.0, 2: 0.30, 3: 0.60}
EXPERIENCE_NAMES = {1: "No previous experience",
                    2: "Intermediate experience", 3: "High experience"}
DAYS_OF_WEEK = ["Monday", "Tuesday", "Wednesday", "Thursday",
                "Friday", "Saturday", "Sunday"]

# --- functions US-5


def round_half_up(value):
    """Return value rounded to 2 decimals, 0.005 always goes up."""
    # the small number corrects computer errors (eg: 3.55 is 3.549)
    return round(value + 0.000001, 2)


def self_study_per_semester(module, module_file,
                            class_hours_semester, experience_level):
    """Return self-study hours/module for the semester."""
    import marine
    # Marine's function: {module: ECTS * 30}
    workload_by_module = marine.hours_per_modules(module_file)
    subject_workload = workload_by_module[module]
    self_study_hours = subject_workload - class_hours_semester
    reduction = REDUCTION_BY_LEVEL[experience_level]

    return self_study_hours * (1 - reduction)


def self_study_per_week(hours_semester):
    """Return the self-study hours of one week."""
    return hours_semester / WEEKS_FOR_SELF_STUDY

# --- US-5: View Self-Study Hours per Module and Week


def view_self_study(selected_modules, module_file,
                    class_hours_by_name, experience_by_name):
    """Show the self-study hours of each module and the totals (US-5).

    Modules without class hours or experience level are skipped.
    Return the exact (not rounded) totals per semester and per week,
    or 0, 0 if there are no modules selected.
    """
    if len(selected_modules) == 0:
        print("No modules selected. Please add modules with option 2.")
        return 0, 0  # return back to main menu

    # totals use the exact values, not the rounded values
    total_semester = 0
    total_week = 0
    counted_modules = 0  # how many modules have complete data

    for module in selected_modules:
        if (module not in class_hours_by_name
                or module not in experience_by_name):
            print(f"{module}: data missing. Please complete it with option 4.")
            continue

        # class hours per semester
        class_hours = class_hours_by_name[module] * WEEKS_FOR_LECTURES
        level = experience_by_name[module]

        hours_semester = self_study_per_semester(module, module_file,
                                                 class_hours, level)
        hours_week = self_study_per_week(hours_semester)

        total_semester += hours_semester
        total_week += hours_week
        counted_modules += 1

        print(f"{module}: {class_hours:.2f} hours class, "
              f"{EXPERIENCE_NAMES[level]}, "
              f"{round_half_up(hours_semester):.2f} hours per semester, "
              f"{round_half_up(hours_week):.2f} hours per week")

    if counted_modules > 0:
        print(f"Total: {round_half_up(total_semester):.2f} "
              "hours per semester, "
              f"{round_half_up(total_week):.2f} hours per week")
    else:
        print("No module has complete data yet.")

    return total_semester, total_week


def total_self_study_per_week(selected_modules, module_file,
                              class_hours_by_name, experience_by_name):
    """Return total self-study hours per week of all modules.

    Only modules with class hours and experience level are counted.
    Nothing is printed (US-6 uses this total).
    """
    total_week = 0

    for module in selected_modules:
        if module in class_hours_by_name and module in experience_by_name:
            class_hours = class_hours_by_name[module] * WEEKS_FOR_LECTURES
            level = experience_by_name[module]
            hours_semester = self_study_per_semester(module, module_file,
                                                     class_hours, level)
            total_week += self_study_per_week(hours_semester)

    return total_week


def self_study_per_week_by_module(selected_modules, module_file,
                                  class_hours_by_name, experience_by_name):
    """Return a dictionary {module: self-study hours per week}.

    Only modules with class hours and experience level included.
    """
    week_hours_by_module = {}

    for module in selected_modules:
        if module in class_hours_by_name and module in experience_by_name:
            class_hours = class_hours_by_name[module] * WEEKS_FOR_LECTURES
            level = experience_by_name[module]
            hours_semester = self_study_per_semester(module, module_file,
                                                     class_hours, level)
            week_hours_by_module[module] = self_study_per_week(hours_semester)

    return week_hours_by_module

# --- function US-6


def ask_free_hours(day):
    """Ask free hours of one day until the input is valid.

    Valid input: 0 to 24, in steps of 0.5. Return that number.
    """
    hours = -1  # start value that is not valid
    while hours < 0:
        answer = input(f"Free hours on {day}: ")
        try:
            value = float(answer)  # letters, special characters = error
        except ValueError:
            print("Invalid number.")
        else:
            if value < 0 or value > 24 or value % 0.5 != 0:
                print("Free hours must be between 0 and 24, in steps of 0.5.")
            else:
                hours = value
    return hours

# --- US-6: Enter Weekly availability to assess self-study time


def enter_free_hours(total_self_study_week):
    """Ask free hours of each day and compare them with the self-study.

    Show the free hours per day and the weekly total, and say if the
    free time is enough for total_self_study_week (from US-5).
    Return a dictionary {day: free hours} for the study plan (US-7).
    """
    free_hours_by_day = {}  # empty dictionary for the free hours/day
    total_free = 0

    for day in DAYS_OF_WEEK:
        hours = ask_free_hours(day)
        free_hours_by_day[day] = hours
        total_free += hours

    print("\nFree hours per day:")
    for day in DAYS_OF_WEEK:
        print(f"{day}: {round_half_up(free_hours_by_day[day]):.2f} hours")
    print(f"\nTotal free time: {round_half_up(total_free):.2f} "
          "hours per week")

    if total_self_study_week == 0:
        print("No self-study total available. "
              "Please complete the module data first with option 4.")
    else:
        difference = total_free - total_self_study_week
        if difference >= 0:
            print(f"The free time is enough, {round_half_up(difference):.2f} "
                  "hours left over.")
        else:
            missing = -difference
            print(f"The free time is not enough, {round_half_up(missing):.2f} "
                  "hours missing.")
    return free_hours_by_day

# --- US-7: Generate a Personalised Weekly Study Plan


def create_study_plan(selected_modules, module_file,
                      class_hours_by_name, experience_by_name,
                      free_hours_by_day):
    """Print the weekly study plan, day by day, using the free hours."""
    if len(selected_modules) == 0:
        print("No modules selected. Please add modules with option 2.")
        return  # return back to main menu

    if len(free_hours_by_day) == 0:
        print("No free hours entered. Please enter them first with option 6.")
        return

    # step 1:
    need_by_module = self_study_per_week_by_module(
        selected_modules, module_file,
        class_hours_by_name, experience_by_name)
    planned_by_module = {}

    if len(need_by_module) == 0:
        print("No module has complete data yet. "
              "Please complete it with option 4.")
        return

    for module in need_by_module:
        planned_by_module[module] = 0

    # step 2: go through the week, day by day, 
    # and give each module its hours.
    print("Weekly study plan:")
    total_free_left = 0

    for day in DAYS_OF_WEEK:
        free_left = free_hours_by_day[day]
        modules_today = 0
        print(f"{day}:", end="")

        for module in need_by_module:
            if (round_half_up(need_by_module[module]) > 0
                    and round_half_up(free_left) > 0):
                hours = need_by_module[module]
                if free_left < hours:
                    hours = free_left

                need_by_module[module] -= hours
                planned_by_module[module] += hours
                free_left -= hours

                if modules_today > 0:
                    print(" and", end="")
                print(f" {module} {round_half_up(hours):.2f} hours", end="")
                modules_today += 1

        if modules_today == 0:
            print(" no study planned", end="")
        print(f", {round_half_up(free_left):.2f} hours remaining.")
        total_free_left += free_left

    # step 3: totals of the week
    print("\nTotal planned for the week:")
    for module in planned_by_module:
        planned = round_half_up(planned_by_module[module])
        print(f"{module}: {planned:.2f} hours")
        if round_half_up(need_by_module[module]) > 0:
            print(f"{round_half_up(need_by_module[module]):.2f} "
                  f"hours of {module} could not be planned.")

    total_planned = sum(planned_by_module.values())
    print(f"\nTotal planned: {round_half_up(total_planned):.2f} hours")
    print(f"Free hours remaining: {round_half_up(total_free_left):.2f} hours")
