import matplotlib.pyplot as plt
import marcela


# US 3
def remove_module(selected_modules):
    """Let the student remove modules from the selection.

    Ask for a number until the student enters 0 or no module
    is left. The class hours and the experience of a removed
    module are deleted too, so US-5 no longer counts it.
    """

    # no selection, nothing to remove
    if len(selected_modules) == 0:
        print("No modules selected. Please add modules with option 2.")
        return  # return back to main menu

    while len(selected_modules) > 0:
        # numbered list, the numbers start at 1
        for i in range(len(selected_modules)):
            print(f"{i+1}. {selected_modules[i]}")
        answer = input("\nNumber of the module to remove (or 0 to exit): ")
        if answer == "0":
            return  # return back to main menu

        # input() returns a string, so the answer is checked as text
        count_selection = len(selected_modules)
        highest = str(count_selection)
        if len(answer) != 1:
            print("\nThis module is not in your selection.\n")
        elif answer < "1" or answer > highest:
            print("\nThis module is not in your selection.\n")
        else:
            # index of list starts at 0, minus 1
            position_to_delete = int(answer) - 1
            name_of_selection = selected_modules[position_to_delete]
            del selected_modules[position_to_delete]
            # delete data from us-4 too
            if name_of_selection in class_hours_by_name:
                del class_hours_by_name[name_of_selection]
                del experience_by_name[name_of_selection]
            print(f"Removed: {name_of_selection}")

    # loop over, last module removed
    print("No modules selected.")


# ------------US 4-------------

# empty dict for us 5
class_hours_by_name = {}
experience_by_name = {}


def enter_class_hours(selected_modules, hours_by_module):
    """Ask for class hours and experience of each selected module.

    Repeat each question until the input is valid. Save both
    values in the two dictionaries above, US-5 needs them.
    """

    # no selection, nothing to enter
    if len(selected_modules) == 0:
        print("No modules selected. Please add modules with option 2.")
        return  # return back to main menu

    for module in selected_modules:
        # workload of the module in hours, from Marine's function
        workload_semester = hours_by_module[module]

        # text instead of a number gives -1, so the loop repeats
        try:
            hours_per_week = float(input(f"{module} - class hours per week: "))
        except ValueError:
            hours_per_week = -1
        # repeat while hours are negative or too high
        # 13 class weeks per semester must stay below the workload
        while hours_per_week < 0 or hours_per_week * 13 >= workload_semester:
            if hours_per_week < 0:
                print("Invalid number.")
            else:
                print(
                    "Class hours must be less" +
                    " than the workload of" +
                    f" {workload_semester} h.")
            # in while, not in if else condition,
            # asking after condition again
            try:
                hours_per_week = float(input(
                    f"{module} - class hours per week: "))
            except ValueError:
                hours_per_week = -1

        # same idea for experience, invalid input gives 0
        try:
            experience = int(input(
                f"{module} - experience" +
                " (1 = no previous experience," +
                " 2 = intermediate, 3 = high): "))
        except ValueError:
            experience = 0
        while experience < 1 or experience > 3:
            print("Invalid choice.")
            try:
                experience = int(input(
                    f"{module} - experience" +
                    " (1 = no previous experience," +
                    " 2 = intermediate, 3 = high): "))
            except ValueError:
                experience = 0

        # turn the number into a text for the output
        if experience == 1:
            experience_name = "no previous experience"
        elif experience == 2:
            experience_name = "intermediate"
        elif experience == 3:
            experience_name = "high"
        hours_per_semester = 13 * hours_per_week
        print(
            f"{module}: {hours_per_week:.2f} h per week," +
            f" {hours_per_semester:.2f} h per semester," +
            f" experience: {experience_name}")

        # writing in dict for -> us 5
        class_hours_by_name[module] = hours_per_week
        experience_by_name[module] = experience
        print()


# US 9
def export_chart(selected_modules, hours_by_week):
    """Save a bar chart with planned and effective study hours.

    The student chooses a week. For each module with complete
    data the chart shows the hours planned up to this week and
    the hours recorded in US-8. The file name is
    progress_week_WW.png.
    """

    # the chart needs modules and at least one recorded week
    if len(selected_modules) == 0:
        print("No modules selected. Please add modules with option 2.")
        return
    if len(hours_by_week) == 0:
        print("No weeks recorded yet.")
        return

    # the keys of hours_by_week are the week numbers
    last_week = max(hours_by_week)
    # 0 -> not a valid week, so the loop starts
    week = 0
    while week < 1 or week > last_week:
        answer = input(
            f"Show progress up to week (1 to {last_week}," +
            f" Enter for {last_week}): ")
        # enter without a number means the last recorded week
        if answer == "":
            week = last_week
        else:
            try:
                week = int(answer)
            except ValueError:
                week = 0
            if week < 1 or week > last_week:
                print(f"\nInvalid week. Enter a number from 1 to {last_week}.")

    # empty lists, filled in the loop below
    names = []
    planned = []
    actual = []
    for module in selected_modules:
        # only modules with class hours and experience from us4
        if module in class_hours_by_name:
            class_hours = class_hours_by_name[module]
            level = experience_by_name[module]
            # planned hours per week with Marcela's functions us5
            semester = marcela.self_study_per_semester(
                module, "modules.txt",
                class_hours * 13, level,
            )
            per_week = marcela.self_study_per_week(
                semester
            )
            names.append(module)
            planned.append(per_week * week)
            # add the recorded hours of all weeks up to this week
            studied = 0
            for current_week in hours_by_week:
                hours_this_week = hours_by_week[current_week]
                if current_week <= week and module in hours_this_week:
                    studied += hours_this_week[module]
            actual.append(studied)

    if len(names) == 0:
        print(
            "No module has complete data yet." +
            " Please complete it with option 4.")
        return

    # draw chart
    chart_hours = {
        "Planned": planned,
        "Effective": actual,
    }
    plt.figure(figsize=(12, 6))
    plt.grouped_bar(
        chart_hours,
        tick_labels=names,
        colors=["green", "blue"],
    )

    plt.title(f"Study progress after week {week}")
    plt.ylabel("Hours")
    plt.legend()

    # the week has two digits in the file name, for example 01
    if week < 10:
        file_name = f"progress_week_0{week}.png"
    else:
        file_name = f"progress_week_{week}.png"
    # save chart as file
    # matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html
    plt.savefig(file_name)
    plt.close()
    print(f"Chart saved as {file_name}")
