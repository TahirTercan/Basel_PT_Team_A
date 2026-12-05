"""Functions for US-1, US-2 and US-8: module list, selection, records."""

from datetime import date, timedelta

import marcela

# -----------------------------------------------------------------------------
# US-1: showing the modules


def load_modules(module_file):
    """Read the assessment modules from the module file.

    Skip empty lines and lines that do not have three parts.
    Return the ECTS per module, the description per module,
    the list of module names and the number of skipped lines.
    """

    ects_by_name = {}
    description_by_name = {}
    skipped_line = 0
    try:
        with open(module_file, "r", encoding="utf-8") as infile:
            for line in infile:
                parts = [part.strip() for part in line.split(";")]
                # check empty lines or not 3 parts format
                if len(parts) != 3 or not parts[1].isdecimal():
                    skipped_line += 1
                    continue
                module, ects, description = parts
                ects_by_name[module] = int(ects)
                description_by_name[module] = description
                module_name = list(ects_by_name.keys())
    except FileNotFoundError:
        print(f"The file {module_file} does not exist.")
    return (ects_by_name, description_by_name, module_name,
            skipped_line)


def show_modules_info(module_file):
    """Print the numbered list of modules with ECTS and description."""

    (ects_by_name, description_by_name,
     module_name, skipped_line) = load_modules(module_file)
    if skipped_line > 0:
        print(f"Skipping {skipped_line} invalid line(s)")
    print("\nBSc Business Information Technology - Semester 1: "
          "Assessment modules")
    for n in range(len(module_name)):
        print(f"{n+1}. {module_name[n]} - {ects_by_name[module_name[n]]} ECTS: "
              f"{description_by_name[module_name[n]]}")


# -----------------------------------------------------------------------------
# US-2: add module to selection and show overall hours to invest


my_modules = []  # personalised module list


def hours_per_modules(module_file):
    """Return the total workload in hours of each selected module.

    The workload is ECTS multiplied by the hours per ECTS.
    """

    ects_by_name = load_modules(module_file)[0]
    hours_by_module = {}  # overall hours/module dictionary
    for module in my_modules:
        if module in ects_by_name:
            hours_by_module[module] = (ects_by_name[module]
                                       * marcela.HOURS_PER_ECTS)
    return hours_by_module


def show_overall_hours(module_file):
    """Print each selected module with its ECTS and total hours."""

    ects_by_name = load_modules(module_file)[0]
    hours_by_module = hours_per_modules(module_file)
    for module in hours_by_module:
        print(f"{module} - {ects_by_name[module]} ECTS: "
              f"{hours_by_module[module]} hours.")


def select_modules(module_file):
    """Let the student add modules to the personalised selection.

    Ask for the module number until the student enters 0 or every module
    is selected. Then print the total hours per selected module and
    return the selection.
    """

    selection = ""
    module_name = load_modules(module_file)[2]
    if my_modules:  # showing the personalised list if smth is already in it
        print("Your current personalised module list is:", my_modules)
        print()
    while selection != 0:
        print("Creating personalised module list - select an option: ")
        for n in range(len(module_name)):
            print(f"{n+1} {module_name[n]}")
        print("0 Exit selection")  # add option to exit on the displayed list
        selection = input("\nSelect which module you are taking this semester "
                          "or 0 to exit: ").strip()
        print()
        if not selection.isdecimal():
            print("Invalid choice. Please select a number from the list.\n")
        else:
            selection = int(selection)
            if selection == 0:
                print("Exiting module selection.\n")
            elif selection < 1 or selection > len(module_name):
                print("Invalid choice. "
                      "Please select a number from the list.\n")
            elif len(my_modules) == len(module_name):
                print("All possible modules are selected, your personalised "
                      "module list is full.")
                print("Exiting module selection.\n")
                selection = 0
            elif module_name[selection-1] in my_modules:
                print("The selected module is already in your "
                      "personalised list:")
                if my_modules:
                    print(my_modules)
                print()
            else:
                my_modules.append(module_name[selection-1])
                print("Module added. Your list is now: ")
                print(my_modules)
                print()
    print("Your personalised module selection with the associated overall "
          "hours to be invested per module is:")
    show_overall_hours(module_file)
    print("\nIf you wish to delete a module from your selection, "
          "select option 3 in the main menu.")
    return my_modules


# -----------------------------------------------------------------------------
# US-8 : Record weekly self study hours and save output file


def show_selected_modules(modules):
    """Print the personalised module selection, or an error if empty."""

    if not modules:
        print("No module selected, please add modules with "
              "option 2 in the main menu.")
    else:
        print(f"Your personalised module selection is: {modules}")


def check_date(given_date):
    """Return the date of a DD.MM.YYYY text, or None if it is invalid."""

    parts = given_date.strip().split(".")
    if len(parts) != 3 or len(parts[2] != 4):
        return None
    if not all(part.isdecimal() for part in parts):
        return None
    day, month, year = (int(part) for part in parts)
    try:
        return date(year, month, day)
    except ValueError:  # for example 31.02.2026
        return None


def ask_start_date():
    """Ask for the Monday of week 1 until is it valid. Return the date."""

    while True:
        asked_date = input("What is the date of the Monday of the first week "
                           "of the semester? (DD.MM.YYYY, e.g. 14.09.2026) ")
        start_date = check_date(asked_date)
        if start_date is None:
            print("Invalid date. Please use the format DD.MM.YYYY.")
        elif start_date.weekday() != 0:
            print("This date is not a Monday. Please enter the Monday "
                  "of the first week.")
        else:
            return start_date


def build_semester_weeks(start_date):
    """Return a dictionary {week number: "DD/MM-DD/MM} for the semester."""

    weeks = {}
    for index in range(marcela.WEEKS_FOR_SELF_STUDY):
        monday = start_date + timedelta(weeks = index)
        sunday = monday + timedelta(days = 6)
        weeks[index + 1] = f"{monday:%d/%m}-{sunday:%d/%m}"
    return weeks


semester_weeks = {}  # filled in main.py with build_semester_weeks()

semester_selfstudy = {}


def show_weeks():
    """Print the table of the semester weeks with their dates."""

    print(f"{"Week":<6}{"Dates":<14}")
    print("-"*20)
    for week, date in semester_weeks.items():
        print(f"{week:<6}{date:<14}")
    print(f"{0:<6}{"exit":<14}")


def ask_week():
    """Ask for a week number until is it valid. Return it (0 = exit)."""

    while True :
        show_weeks()
        week_to_record = int(input("For which week would you like to record your "
                                    "effective self-study hours? "
                                    "(type in only the week number) ").strip())
        week = int(week_to_record) if week_to_record.isdecimal() else -1  # -1 not an acceptable number
        if week != 0 and week not in semester_weeks:
            print(f"\nInvalid week number, please enter a whole number "
                  f"between {min(semester_weeks)} and {max(semester_weeks)}.")
        else:
            return week


def ask_finished(week):
    """Ask fi the self-study of the week is done. Return True or False."""

    while True:
        finished = input(f"Are you finished with your self-study for week "
                         f"{week}? yes/no ").strip().lower()
        if finished in ("yes", "no"):
            return finished == "yes"
        print("Invalid answer. Please answer only by yes or no.")


def ask_hours(module, week_to_record):
    """Ask for hours studied for one module. Return a valid number."""

    while True:
        answer = input(f"How many hours of self-study would you like "
                      f"to record for {module} for week {week_to_record}? "
                      f"(please enter only up to 2 decimals) ")
        try:
            hours = float(answer.strip().replace(",","."))
        except ValueError:
            print("Invalid self-study input. "
                  "Please enter a number, for example 2.5.")
            continue
        if hours < 0:
            print("Your self-study time cannot be negative.")
        elif hours > 168:
            print("That's more hours than there are in a week, "
                   "are you sure you haven't made a typo?")
        else:
            return round(hours, 2)


def record_effective_selfstudy(selected_module):
    """Ask for a week and the hours studied per selected module.

    Store the hours in semester_selfstudy, replacing an earlier
    record of the same week. Return the recorded week, or None if
    nothing to record.
    """

    print("Weekly record of self-study hours.")
    week_to_record = ask_week()
    if week_to_record == 0:
        print("Exiting self-study hours per week recording.")
        return None
    if not ask_finished(week_to_record):
        print(f"\nCome back to record your hours when you are finished "
              f"with your self-study for week {week_to_record}.")
        return None
    print("\nGood job! Let's record your self-study hours.\n")
    recorded_weekly_hours = {}
    for module in selected_module:
        recorded_weekly_hours[module] = ask_hours(module, week_to_record)
    semester_selfstudy[week_to_record] = recorded_weekly_hours
    return week_to_record


def show_planned_effective_selfstudy(selected_module,
                                     module_file,
                                     class_hours_by_name,
                                     experience_by_name):
    """Record the studied hours, then compare them with the plan.

    For each recorded week and module, print the planned and the
    effective self-study hours.
    """

    week = record_effective_selfstudy(selected_module)
    if week is None:
        return
    
    supposed_selfstudy = marcela.self_study_per_week_by_module(
        selected_module, module_file,
        class_hours_by_name, experience_by_name)
    
    print(f"\nHere is your recording for week {week}:")
    for module, recorded_weekly_hours in semester_selfstudy[week].items():
            effective = marcela.round_half_up(recorded_weekly_hours)
            if module in supposed_selfstudy:
                supposed = marcela.round_half_up(supposed_selfstudy[module])
                print(f"For {module}, you were supposed to invest "
                      f"{supposed:.2f} hours of self study and you "
                      f"effectively invested {effective:.2f} hours.")
                if supposed <= effective:
                    print(f"Well done! You have studied enough for {module} "
                          f"for week {week}.")
                else:
                    print(f"Your effective self-study hours for {module} "
                          f"for week {week} was insufficent. "
                          "Be careful not to fall behind!")
            else:
                print(f"{module}: {effective:.2f} hours recorded. No planned "
                      "hours yet, please complete option 4.")
    print("\nYour self-study record was created!")


def save_selfstudy_data(selected_module,
                        class_hours_by_name,
                        experience_by_name,
                        semester_selfstudy,
                        start_date):
    """Write the start date, selection, class hours, experience and records.

    Save everything to selfstudy_records.txt so that the next program
    start can load it again.
    """

    with open("selfstudy_records.txt", "w", encoding="utf-8") as outfile:
        outfile.write("Your semester starts on:\n")
        outfile.write(f"{start_date:%d.%m.%Y}\n")
        
        outfile.write("\nYour selected modules are:\n")
        for module in selected_module:
            outfile.write(f"{module}\n")

        outfile.write("\nThe class hours are:\n")
        for module in selected_module:
            if module in class_hours_by_name:
                outfile.write(f"{module}: {class_hours_by_name[module]}\n")

        outfile.write("\nYour experience level are:\n")
        for module in selected_module:
            if module in experience_by_name:
                outfile.write(f"{module}: {experience_by_name[module]}\n")

        outfile.write("\n\nYour effective recorded self-study hours are:\n")
        for week, recorded_weekly_hours in sorted(
            semester_selfstudy.items()):
            outfile.write(f"\nWeek: {week}\n")
            for module, hours in recorded_weekly_hours.items():
                if module in selected_module:
                    outfile.write(f"{module}: {hours}\n")


def load_selfstudy_data():
    """Load saved data session from selfstudy_records.txt.

    Return the selected modules, the class hours, the experience
    levels, the recorded self-study hours per week and the start date
    of the semester (None if the file has no valid date).
    """

    selected_module = []
    class_hours_by_name = {}
    experience_by_name = {}
    semester_selfstudy = {}
    start_date = None

    current_selection = ""
    with open("selfstudy_records.txt", "r", encoding="utf-8") as infile:
        for line in infile:
            line = line.strip()
            if line == "":
                continue
            elif line == "Your semester starts on:":
                current_selection = "start_date"
            elif line == "Your selected modules are:":
                current_selection = "modules"
            elif line == "The class hours are:":
                current_selection = "class_hours"
            elif line == "Your experience level are:":
                current_selection = "experience_level"
            elif line == "Your effective recorded self-study hours are:":
                current_selection = "selfstudy"
            elif current_selection == "modules":
                selected_module.append(line)
            elif current_selection == "class_hours":
                module, hours = line.split(":")
                class_hours_by_name[module] = float(hours)
            elif current_selection == "experience_level":
                module, experience = line.split(":")
                experience_by_name[module] = int(experience)
            elif current_selection == "selfstudy":
                if line.startswith("Week:"):
                    week = int(line.split(":")[1])
                    semester_selfstudy[week] = {}
                else:
                    module, hours = line.split(":")
                    semester_selfstudy[week][module] = float(hours)
    return (selected_module, class_hours_by_name,
            experience_by_name, semester_selfstudy, start_date)