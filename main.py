"""Study Planner: console entry point."""

import marcela
import marine
import tahir


MENU = (
    "1 Show module list",
    "2 Add modules",
    "3 Remove a module",
    "4 Enter class hours and experience",
    "5 View self-study hours per module and week",
    "6 Enter free hours per day",
    "7 Create study plan",
    "8 Record studied hours",
    "9 Export bar chart",
    "0 Exit the program",
)

MODULE_FILE = "modules.txt"

def show_record():
    """Print modules, class hours and experience level from selfstudy_records.txt."""

    (selected_module, class_hours_by_name,
     experience_by_name, _) = marine.load_selfstudy_data()
    print(f"Your modules from last session are:")
    for module in selected_module:
        class_hours = class_hours_by_name[module]
        level = experience_by_name[module]
        print(f"{module} - {class_hours} hours of class, experince level: {level}.")


def load_previous_session():
    """Load the saved records or start a new session.

    Read selfstudy_records.txt. If the file does not exist, tell the
    user that a new session starts.
    """

    try:
        (marine.my_modules,
         tahir.class_hours_by_name,
         tahir.experience_by_name,
         marine.semester_selfstudy) = marine.load_selfstudy_data()
        print("\nPrevious recording successfully loaded.")
        show_record()
        print("\nYou can now directly select option 6.")
    except FileNotFoundError:
        print("\nNo previous recording was found. "
              "You are starting a new session.")
        print("Please run through the program until at least "
              "option 8 of the main menu to save.")


def main():
    """Run the Study Planner menu until the user chooses 0."""
    ects_by_name = marine.load_modules(MODULE_FILE)[0]
    if not ects_by_name:
        print("No modules available. Please check modules.txt.")
        return
    free_hours_by_day = {}  # filled with US6 and used later for US7
    choice = ""
    while choice != "0":
        print("\nMain Menu - select an option")
        for option in MENU:
            print(option)
        choice = input("\nChoose an option or 0 to exit: ").strip()
        print()
        if choice == "1":
            marine.show_modules_info(MODULE_FILE)
        elif choice == "2":
            marine.select_modules(MODULE_FILE)
        elif choice == "3":
            tahir.remove_module(marine.my_modules)
        elif choice == "4":
            tahir.enter_class_hours(marine.my_modules, ects_by_name)
        elif choice == "5":
            marcela.view_self_study(
                marine.my_modules, MODULE_FILE,
                tahir.class_hours_by_name, tahir.experience_by_name)
        elif choice == "6":
            total_week = marcela.total_self_study_per_week(
                marine.my_modules, MODULE_FILE,
                tahir.class_hours_by_name, tahir.experience_by_name)
            free_hours_by_day = marcela.enter_free_hours(total_week)
        elif choice == "7":
            marcela.create_study_plan(
                marine.my_modules, MODULE_FILE,
                tahir.class_hours_by_name, tahir.experience_by_name,
                free_hours_by_day)
        elif choice == "8":
            marine.show_selected_modules(marine.my_modules)
            if marine.my_modules:
                marine.show_planned_effective_selfstudy(
                    marine.my_modules, MODULE_FILE,
                    tahir.class_hours_by_name, tahir.experience_by_name)
                marine.save_selfstudy_data(
                    marine.my_modules, tahir.class_hours_by_name,
                    tahir.experience_by_name, marine.semester_selfstudy)
        elif choice == "9":
            tahir.export_chart(marine.my_modules, marine.semester_selfstudy)
        elif choice == "0":
            print("Good bye\n")
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    load_previous_session()
    main()