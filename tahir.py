import matplotlib.pyplot as plt
import marcela
#US 3
def remove_module(selected_modules):
    if len(selected_modules) == 0:
        print("No modules selected. Please add modules with option 2.")
        return # return back to main menu
    while len(selected_modules) > 0:
        for i in range(len(selected_modules)):
            print(f"{i+1}. {selected_modules[i]}")
        answer = input("\nNumber of the module to remove (or done): ")
        if answer == "done":
            return # return back to main menu
        count_selection = len(selected_modules)
        highest = str(count_selection)
        if len(answer) != 1:
            print("\nThis module is not in your selection.\n")
        elif answer < "1" or answer > highest:
            print("\nThis module is not in your selection.\n")
        else:
            position_to_delete = int(answer) - 1
            name_of_selection = selected_modules[position_to_delete]
            del selected_modules[position_to_delete]
            if name_of_selection in class_hours_by_name:
                del class_hours_by_name[name_of_selection]
                del experience_by_name[name_of_selection]
            print(f"Removed: {name_of_selection}")
    print("No modules selected.")


#------------US 4-------------

#empty dict for us 5
class_hours_by_name = {} 
experience_by_name = {}

def enter_class_hours(selected_modules, ects_by_name):
    if len(selected_modules) == 0:
        print("No modules selected. Please add modules with option 2.")
        return # return back to main menu
    for module in selected_modules:
        workload_semester = int(ects_by_name[module]) * 30
        try: 
            hours_per_week = float(input(f"{module} - class hours per week: "))
        except ValueError:
            hours_per_week = -1
        while hours_per_week < 0 or hours_per_week * 13 >= workload_semester: #solange die Std negativ sind oder mehr als workload
            if hours_per_week < 0:
                print("Invalid number.")
            else: 
                print(f"Class hours must be less than the workload of {workload_semester} h.")
            try:
                hours_per_week = float(input(f"{module} - class hours per week: ")) #in while, not in if else condition, asking after condition again
            except ValueError:
                hours_per_week = -1
        try:
            experience = int(input(f"{module} - experience (1 = no previous experience, 2 = intermediate, 3 = high): "))
        except ValueError:
            experience = 0
        while experience < 1 or experience > 3:
            print("Invalid choice.")
            try:
                experience = int(input(f"{module} - experience (1 = no previous experience, 2 = intermediate, 3 = high): "))
            except ValueError:
                experience = 0
        if experience == 1:
            experience_name = "no previous experience"
        elif experience == 2:
            experience_name = "intermediate"
        elif experience == 3:
            experience_name = "high"
        hours_per_semester = 13 * hours_per_week
        print(f"{module}: {hours_per_week:.2f} h per week, {hours_per_semester:.2f} h per semester, experience: {experience_name}")
        #writing in dict for -> us 5
        class_hours_by_name[module] = hours_per_week 
        experience_by_name[module] = experience
        print()
    

#US 9
def export_chart(selected_modules, hours_by_week):
    if len(selected_modules) == 0:
        print("No modules selected. Please add modules with option 2.")
        return
    if len(hours_by_week) == 0:
        print("No weeks recorded yet")
        return
    last_week = max(hours_by_week)
    week = 0 
    while week < 1 or week > last_week:
        answer = input(f"Show progress up to week (1 to {last_week}, Enter for {last_week}): ")
        if answer == "":
            week = last_week
        else:
            try:
                week = int(answer)
            except ValueError:
                week = 0
            if week < 1 or week > last_week:
                print(f"\nInvalid week. Enter a number from 1 to {last_week}.")
    #create emtpy lists, collects from marcelas calc.
    names = []
    planned = []
    actual = [] 
    for module in selected_modules:
        if module in class_hours_by_name:
            class_hours = class_hours_by_name[module]
            level = experience_by_name[module]
            semester = marcela.self_study_per_semester(
                module, "modules.txt",
                class_hours * 13, level,
            )
            per_week = marcela.self_study_per_week(
                semester
            )
            names.append(module)
            planned.append(per_week * week)
            studied = 0
            for current_week in hours_by_week:
                if current_week <= week and module in hours_by_week[current_week]:
                    studied += hours_by_week[current_week][module]
            actual.append(studied)
    if len(names) == 0:
        print("No module has complete data yet. Please complete it with option 4.")
        return
    #draw chart
    hours_test = {
        "planned": planned,
        "actual": actual,
    }
    plt.figure(figsize=(12, 6))
    plt.grouped_bar(
        hours_test,
        tick_labels= names,
        colors=["green", "blue"],
    )
    
    plt.title(f"Study progress after week {week}")
    plt.ylabel("Hours")
    plt.legend()
    if week < 10:
        file_name = f"progress_week_0{week}.png"
    else:
        file_name = f"progress_week_{week}.png"
    #and safe chart as file
    plt.savefig(file_name) #matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html
    plt.close()
    print(f"Chart saved as {file_name}")

#Test
#enter_class_hours(["Mathematics_1", "Statistics_1"], {"Mathematics_1": 3, "Statistics_1": 3})

#print(class_hours_by_name)
#print(experience_by_name)