# Study Planner (Console)

## 📝 Analysis

**Problem**
Part-time students (who) experiences difficulty planning how many hours of self study their 
modules require per week (what), when they plan their week alongside their job and FH 
lectures (where) resulting in too little time for self-study and fall behind (why).​


**Scenario**

Study Planner solves the part of the problem where the weekly self-study hours are worked out and distributed: a student selects the modules of the semester, enters the class hours and the experience level and the free hours of the week, and gets the self-study hours per module and a study plan for the week. Every week, the student records the hours actually studied and can export a chart that compares the planned and the effective hours from the beginning of the semester until a chosen week.

### 👤 User Roles

| Role | Description |
|------|-------------|
| **Student** | A part-time BSc BIT student who works alongside the degree program and plans the weekly self-study for the modules of the current semester. |


### 📖 User Stories

---
#### US-1 : Display list of the assessment modules
**As a** student, **I want** to see a numbered list of the five assessment modules of my program with their ECTS and a short description of each of them, **so that** I can have an overview of the modules of the first semester without looking them up somewhere else. 

**Acceptance criteria**
- The assessment modules list, their ECTS and description are displayed when selecting option 1 in the main menu.
- Each module is shown on its own line in the format "Name of the module - number of ECTS: description".
- The displayed list starts at 1 and follows the order in modules.txt.
- **Given** modules.txt contains the five assessment modules, **when** the list is displayed, **then** five lines are shown.
- **However, given** a line in modules.txt does not have the format "Name;ECTS;description", **then** this line is skipped with the message "Skipping {nb of line} invalid line(s)” and the other modules are still displayed.

---
#### US-2: Select modules to calculate overall hours for each 
**As a** student, **I want** to add modules from the list to my selection, **so that** I can calculate the total semester workload for the modules I am taking.

**Acceptance criteria**
- The list of modules with their associated number is displayed to allow the student to know which number should be selected depending on which class is taken, in the format "Name of the module", when selecting option 2 in the main menu.
- The displayed list starts at 1. and follows the order in modules.txt.
- The program will ask which module should be added to the personalised selection.
- If the selection is done, the calculation of the overall hours of the selected modules will be displayed. Each line will display one module and its associated overall hours in the format "Name of the module - Number of ECTS: {overall hours to invest for module} hours.".
- **Given** the module 1 Mathematics_1 which represents 3 ECTS,**when** the module selection consists of Mathematics_1, **then** the overall hours for this module will be displayed, i.e. 90 hours.
- **However, given** a number is not an option in the list,  **then** the message "Invalid choice. Please select a number from the list." will be displayed and the selecting question will be asked again.
- **However, given** a number is already selected, **then** the message "The selected module is already in your personalised list" will be displayed, the personalised list will be displayed and the selecting question will be asked again.

---
#### US-3: Remove a module 
**As a** student, **I want** to remove a selected module, **so that** I can correct a wrong entry without re-entering everything again. 

**Acceptance criteria**
- When option 3 is selected in the main menu, the selected modules are displayed as a numbered list in the format "Number. Name of the module", followed by the question "Number of the module to remove (or 0 to exit):".
- A valid input is a number from this list. After removing, the message "Removed: Name of the module" and the remaining selection are displayed, and the question is asked again. Entering "0" returns to the main menu.
- The class hours and the experience of a removed module are removed as well, so US-5 no longer counts it.
- **Given** the selection is 1. Mathematics_1 and 2. Statistics_1, **when** the student enters 2, **then** the message "Removed: Statistics_1" and the remaining selection "1. Mathematics_1" are displayed, and the question is asked again.
- **However, given** the student enters a number that is not in the list for example 3, text instead of a number, or nothing, **then** the message "This module is not in your selection." is displayed and the question "Number of the module to remove (or 0 to exit):" is asked again.
- **However, given** the student removes the last module of the selection, **then** the messages "Removed: Name of the module" and "No modules selected." are displayed and the program displays the main menu.
- **However, given** no modules were selected previously, **then** the message “No modules selected. Please add modules with option 2.” is displayed and the main menu is shown again.


---
#### US-4: Enter class hours and personal experience
**As a** student, **I want** to enter my class hours per week and my personal experience for each selected module, between no previous experience, intermediate or high, **so that** my self-study hours reflect my personal starting point.

**Acceptance criteria**
- When option 4 is selected in the main menu, the program asks two questions for each selected module: "Name of the module - class hours per week:" and "Name of the module - experience (1 = no previous experience, 2 = intermediate, 3 = high):".
- Class hours are a number of 0 or more. The class hours per semester are the class hours per week times 13 class weeks. The class hours per semester must be smaller than the total workload of the module (ECTS x 30 hours). Otherwise no time would be left for self-study.
- The experience is entered as the number 1, 2 or 3. It reduces the self-study hours calculated in US-5:
	- For no previous experience = 0%
	- For intermediate experience = 30%
	- For high experience = 60%
Self study hours for Math module (3ECTS) = ((30hrs * 3 ECTS) - class hours per semester) * (1 - experience %)
- After both inputs, the line "Name of the module: class hours per week, class hours per semester, experience" is displayed, hours with two decimal places. New inputs replace the old values.
- **Given** Mathematics_1 (3 ECTS) is selected, **when** the student enters 1.5 and 2, **then** the program shows "Mathematics_1: 1.50 h per week, 19.50 h per semester, experience: intermediate".
- **Given** Mathematics_1 with 19.5 class hours per semester, **when** the student chooses level 2, **then** the self-study is 49.35 hours (shown in US-5).
- **However, given** the student enters 7 class hours for a 3 ECTS module (7 x 13 = 91 h, more than 90 h), **then** the program shows "Class hours must be less than the workload of 90 h." and asks again.
- **However, given** the student enters -1, "1,5", letters or nothing as class hours, **then** the program shows "Invalid number." and asks again.
- **However, given** the student enters 0, 4, 1.5 or letters as level, **then** the program shows "Invalid choice." and asks again.
- **However, given** no modules are selected, **then** the program shows "No modules selected. Please add modules with option 2." and the main menu is shown again. 


---
#### US-5: View Self-Study Hours per Module and Week
**As a** student, **I want** to see how many hours of self-study each module requires per semester and per week, **so that** I can plan my week realistically.

**Acceptance criteria**
- When the student selects the option to view self-study hours in the main menu, the program will display the list of modules from the personalised selection, together with the class hours and the experience level entered by the student in US-4.
- For each module, the program will display the self-study hours per semester, calculated as ((30 hrs * ECTS) - class hours) * (1 - experience %), and the self-study hours per week, calculated as self-study hours per semester / 14.
- The program will display the total self-study hours per week across all selected modules, so the student can plan the whole week realistically.
- All values will be displayed rounded to 2 decimal places using the round-half-up rule, while the totals are calculated from the unrounded values.
- "No previous experience" is an explicit option (0%) and is different from not having entered any experience level.
- **Given** Math represents 3 ECTS and 19.50 hours of class per semester (1.5 per week), **when** the student selects intermediate experience, **then** the program will display 49.35 hours of self-study per semester and 3.53 hours per week.
- **Given** the personalised selection contains Math (3 ECTS, 19.50 hours of class per semester, intermediate experience) and Programming (6 ECTS, 39.00 hours of class per semester, no previous experience), **when** the student views the self-study hours, **then** the program will display 49.35 hours per semester and 3.53 hours per week for Math, 141.00 hours per semester and 10.07 hours per week for Programming, and a total of 190.35 hours per semester and 13.60 hours per week.
- **However**, **given** a module was selected but its class hours or experience level were not entered, **then** the program will display the message "<module>: data missing. Please complete it with option 4.", and the module will not be included in the totals. If no module has complete data, the program will display the message "No module has complete data yet." and no totals.
- **However**, **given** no modules are selected, **then** the program will display a message asking the student to add modules first (option 2).

---
#### US-6: Enter Weekly availability to assess self-study time
**As a** student, **I want** to enter my free hours for each day of the week, **so that** I can see whether my free time is enough for my self-study.

**Acceptance criteria**
- When the student selects the option to enter free hours in the main menu, the program will ask the student for the free hours of each day of the week, from Monday to Sunday, one day at a time.
- Each value must be a number between 0 and 24 (both included) and must be a multiple of 0.5 (for example 2 or 2.5, but not 2.25). If the value is not valid, the program will display an error message and ask the student to enter it again, without moving on to the next day.
- Once all seven days are entered, the program will display the free hours per day and the total free hours per week.
- The program will compare the total free hours per week with the total self-study hours per week from US-5 (unrounded value), and will tell the student whether the free time is enough or not. If it is not enough, it will display how many hours are missing. If it is enough, it will display how many hours are left over.
- Hours are displayed rounded to 2 decimal places using the round-half-up rule, while the comparison and the difference are calculated from the unrounded values.
- **Given** the total self-study is 13.60 hours per week (Math with intermediate experience and Programming with no previous experience, as in US-5), **when** the student enters 2 free hours from Monday to Friday, 4 hours on Saturday and 3.5 hours on Sunday, **then** the total free time is 17.50 hours and the program will display that the free time is enough, with 3.90 hours left over.
- **Given** the total self-study is 13.60 hours per week, **when** the student enters 1 free hour from Monday to Friday and 0 hours on Saturday and Sunday, **then** the total free time is 5.00 hours and the program will display that the free time is not enough, with 8.60 hours missing.
- **However**, **given** a student enters a negative number, a number higher than 24, a number that is not a multiple of 0.5 (e.g. 2.25), or a non-numeric or empty value (e.g. "abc"), **then** the program will display an error message and ask the student to enter the value again, without moving on to the next day.
- **However**, **given** there is no self-study total available from US-5 (no module has its class hours and experience level completed), **then** the program will display a message asking the student to complete the module data first with option 4.

---
#### US-7: Generate a Personalised Weekly Study Plan
**As a** student, **I want** to get a study plan that distributes my self-study hours over my free hours, **so that** I need less time to plan my week.

**Acceptance criteria**
- When the student selects the option to get a study plan in the main menu, the program will display a weekly plan with, for each day from Monday to Sunday, the modules to study and the hours assigned to each of them.
- The weekly self-study hours of each module (US-5, unrounded values) will be distributed over the free hours of each day (US-6), and the hours assigned to a day will never exceed the free hours of that day.
- Only modules with class hours and experience level completed (US-4) are included in the plan.
- The program will display, for each day, the hours assigned to each module and the free hours that remain, and, for each module, the total hours planned for the week, so the student can check that they match the weekly self-study hours of US-5.
- A day with no hours planned will be displayed as "no study planned", together with its remaining free hours.
- All values will be displayed rounded to 2 decimal places using the round-half-up rule, while the plan is calculated from the unrounded values.
- The plan is filled from Monday to Sunday. On each day, the modules are planned in the order of the personalised selection: each module gets the hours it still needs, or the free hours that are left that day, whichever is smaller.
- If the free hours of the week are not enough, the hours of a module that do not fit will be displayed as "could not be planned".
- **Given** Math needs 3.53 hours per week (3 ECTS, 19.50 hours of class per semester, intermediate experience) and Programming needs 10.07 hours per week (6 ECTS, 39.00 hours of class per semester, no previous experience), **when** the student has 17.50 free hours per week (2.5 hours from Monday to Friday, 3 hours on Saturday and 2 hours on Sunday), **then** the program will display the following plan:
  - Monday: Math 2.50 hours, 0.00 hours remaining.
  - Tuesday: Math 1.03 hours and Programming 1.48 hours, 0.00 hours remaining.
  - Wednesday, Thursday and Friday: Programming 2.50 hours each, 0.00 hours remaining.
  - Saturday: Programming 1.10 hours, 1.90 hours remaining.
  - Sunday: no study planned, 2.00 hours remaining.
  - Math: 3.53 hours, Programming: 10.07 hours.
  - Total planned: 13.60 hours.
  - Free hours remaining: 3.90 hours.
- **Given** the same modules, **when** the student has 1 free hour from Monday to Friday and 0 hours on Saturday and Sunday, **then** the program will display the following plan:
  - Monday, Tuesday and Wednesday: Math 1.00 hours each, 0.00 hours remaining.
  - Thursday: Math 0.53 hours and Programming 0.48 hours, 0.00 hours remaining.
  - Friday: Programming 1.00 hours, 0.00 hours remaining.
  - Saturday and Sunday: no study planned, 0.00 hours remaining.
  - Math: 3.53 hours, Programming: 1.48 hours.
  - 8.60 hours of Programming could not be planned.
  - Total planned: 5.00 hours.
  - Free hours remaining: 0.00 hours.
- Because the values are rounded only for display, the hours shown for a day can differ by 0.01 from the free hours of that day.
- **However**, **given** no modules are selected, no free hours have been entered, or no module has its class hours and experience level completed, **then** the program will display a message asking the student to select modules (option 2), enter the free hours (option 6) or complete the module data (option 4), and no plan will be created.

---
#### US-8: Record weekly studied hours
**As a** student, **I want** to keep a weekly record of the hours I actually studied for each of my selected module, **so that** I can see if I am falling behind over the weeks and if so from how much.

**Acceptance criteria**
- When the option 8 is selected in the main menu and modules are selected, the program displays "Your personalised module selection is: <modules>".
- The program displays the 14 weeks fo self-study of the semester with their dates (Monday to Sunday, calculated from teh start date the student entered at the first start), as well as the option 0 to exit, and asks for the week number. If the week number is invalid (letters, negqtive, a decimal or a week outside 1-14), the program shows "Invalid week number, please enter a whole number between 1 and 14." and asks again. The program then asks "Are you finished with your self-study for week <week nb>? yes/no". If the answer is "no", the program shows "Come back to record your hours when you are finished with your self-study for week <week nb>." and records nothing. Only with "yes" does it ask, for each selected module, the hours studied.
- After the recording, for each module the program displays "For <module>, you were supposed to invest X hours of self study and you effectively invested Y hours." (rounded to 2 decimals, round-half-up). If Y is at least X, the program displays "Well done! You have studied enough."; otherwise "Your self-study hours were insufficient. Be careful not to fall behind!". A module without class hours or experience level (US-4) is shown with its recorded hours and the message "No planned hours yet, please complete option 4.".
- After each recording, the program writes the file selfstudy_records.txt in the project folder, where the personalised module selection, the hours of class per selected module, the experience of the user for each selected modules and the record of self-study hours per week is saved. The date of the Monday of week 1 (format DD.MM.YYYY) is asked only once, at the first start, and is saved at the top of the file; at the next starts it is read from the file. The weeks are written in ascending order, whatever the order in which they were recorded. In the format:"  
	Your semester starts on:
	DD.MM.YYYY

	Your selected modules are:  
	modules  

	The class hours are:  
	module: class hours 

	Your experience level are:  
	module: experience  


	Your effective recorded self-study hours are: 

	Week: nb of week  
	module:hours"   
E.g.:“
	Your semester starts on:
	14.09.2026

	Your selected modules are:  
	Mathematics_1 

	The class hours are:  
	Mathematics_1: 1.5 

	Your experience level are:  
	Mathematics_1: 2 


	Your effective recorded self-study hours are:

	Week: 1  
	Mathematics_1: 3.5”.
- At program start, the file is read and the message “Previous recording successfully loaded.” is displayed with the modules, class hours and experience of the last session, and the program does not ask for the start date again.
- If a week is recorded a second time, the new value replaces the old one. There is one value per module and week.
- **Given** the personalised selection of module is Mathematics_1, the student selected intermediate experience and 1.5hours of class per week, **when** the week selected is week 1, the student is all done with the self-study this week and the recorded self-study hours for this module are 2 hours, **then** the program displays "For Mathematics_1, you were supposed to invest 3.53 hours of self study and you effectively invested 2.00 hours." and "Your self-study hours were insufficient. Be careful not to fall behind!".
- **However, given** no modules were selected, **then** the program will show the error message "No module selected, please add modules with option 2 in the main menu.".
- **However, given** selfstudy_records.txt does not exist at the start of the program, **then** the message “No previous recording was found. You are starting a new session. Please run through the program until at least option 8 of the main menu to save.” is displayed and the program starts with an empty selection.
- **However, given** the input for the amount of self-study is more than 168h per week for a module, **then** the message "That's more hours than there are in a week, are you sure you haven't made a typo?" is displayed and the program asks to input the self-study hours again.
- **However, given** the student enters a negative number, **then** the program shows "Your self-study time cannot be negative." and asks again.
- **However, given** the student enters letters, an empty value or nan, **then** the program shows "Invalid self-study input. Please enter a number, for example 2.5." and asks again (this needs the nan fix from my last report).
- **However, given** the student enters a comma as decimal separator (for example 2,5), **then** the value is accepted as 2.5. Values are rounded to 2 decimals.
- **However, given** the student enters an invalid date at the first start (wrong format, impossible date like 31.02.2026 or a day that is not a Monday), **then** the program shows "Invalid date. Please use the format DD.MM.YYYY." or "This date is not a Monday. Please enter the Monday of the first week." and asks again.

---
#### US-9: Export bar chart from beginning of semester until given week
**As a** student, **I want** to export a bar chart of my planned and effective study hours per module from the beginning of the semester until a given week, **so that** I can see directly in which module I am behind.

**Acceptance criteria**
- When option 9 is selected in the main menu, the program asks "Show progress up to week (1 to N, Enter for N):", where N is the last week recorded in US-8. An empty input means week N. The entered week is called W below.
- For each selected module, the chart compares the planned hours (hours per week from US-5 times W) with the hours recorded in US-8 for the weeks 1 to W. A week without a record counts as 0 hours.
- The chart shows two bars per module, Planned in green and Effective in blue, with the title "Study progress after week W", the module names on the x-axis and "Hours" on the y-axis.
- The program saves the chart as "progress_week_WW.png" in the project folder (W as two digits, an existing file is replaced) and shows "Chart saved as progress_week_WW.png".
- **Given** Mathematics_1 and Statistics_1 are selected, Statistics_1 needs 4.80 hours per week and the student recorded 3.0 hours in week 1 and 4.0 hours in week 2 for it, **when** the student enters 2, **then** the file "progress_week_02.png" shows both modules, Statistics_1 with 9.60 h planned and 7.00 h effective, and the program shows "Chart saved as progress_week_02.png".
- **However, given** the student enters 0, a week after the last recorded one, or letters, **then** the program shows "Invalid week. Enter a number from 1 to N." and asks again.
- **However, given** no week is recorded yet, **then** the program shows "No weeks recorded yet." and creates no file.
- **However, given** no modules are selected, **then** the program shows "No modules selected. Please add modules with option 2." and displays the main menu.
- **However, given** no selected module has class hours and experience yet, **then** the program shows "No module has complete data yet. Please complete it with option 4." and creates no file.

---
**Use cases:**

- Show Assessment modules (from modules.txt)
- Create personalised selection (choose modules)
- Generate personalised weekly study plan
- Save recorded self-study hours (to selfstudy_records.txt)
- Export bar chart (to progress_week_WW.png)

## ✅ Project Requirements
Each app must meet the following three criteria in order to be accepted :

1. Interactive app (console input)
2. Data validation (input checking)
3. File processing (read/write)
---

### 1. Interactive App (Console Input)
The application interacts with the user via the console. Users can:
- View the assessment modules, their ECTS and a short description
- Select modules that are taken to create a personalised selection
- Remove a module from this selection
- Enter the amount of weekly hours of class per module and select their personal experience
- View how many hours of self-study should be invested per week and per module
- Enter weekly availability to compare with the amount of self-study that should be invested
- Generate a personalised weekly study plan
- Record and save self-studied hours on a weekly basis
- Create a bar chart export to compare should be and done study hours
---

### 2. Data Validation

The program checks every input before it uses it: 
- menu option 
- module number
- class hours 
- experience level
- free hours
- week number
- studied hours 

If an input is wrong, the program shows a message and asks again. The exact cases are the "However, given" lines in the user stories above. Code examples will be added when the functions are written.

- **Menu option (main.py):** 
The main menu accepts only the options 0 to 9. Every other input shows a message and the menu is displayed again:

	```python
	else:
	    print("Invalid choice.")
	```
	This also works for letters and empty input, because the input stays text and is only compared.

- **Personalised module selection (US-2):** 
The program asks the user to input the number of a module to add it to the personalised selection.

	```python
	if not selection.isdecimal():
            print("Invalid choice. Please select a number from the list.\n")
	```
	This rejects input that are not numbers.

- **Class hours (US-4):** 
The program asks again until the class hours are 0 or more and the class hours per semester are smaller than the workload of the module:

	```python
	while hours_per_week < 0 or hours_per_week * 13 >= workload_semester:
	    if hours_per_week < 0:
	        print("Invalid number.")
	    else:
	        print(f"Class hours must be less than the workload of {workload_semester} h.")
	    try:
            hours_per_week = float(input(f"{module} - class hours per week: "))
        except ValueError:
            hours_per_week = -1
	```
	This rejects letters, empty input, negative numbers and too many class hours. Letters and empty input raise a ValueError. The program then sets -1 and the loop asks again.

- **Self study hours (US-5):**
The program only includes a module in the calculation when both class hours and experience level are given. Otherwise it shows an error message and skips the module:

	```python
	if (module not in class_hours_by_name
	        or module not in experience_by_name):
		print(f"{module}: data missing. Please complete it with option 4.")
		continue
	```
This skips modules with missing data, so they are not counted in the totals.

- **Free hours (US-6):**
The program asks again for the same day until the free hours are a number between 0 and 24, in steps of 0.5:

	```python
	try:
		value = float(answer)
	except ValueError:
		print("Invalid number.")
	else:
		if value < 0 or value > 24 or value % 0.5 != 0:
			print("Free hours must be between 0 and 24, in steps of 0.5.")
		else:
			hours = value
	```
This rejects letters, special characters, a comma (e.g. 1,5), empty input, negative numbers, numbers > 24 and numbers that are not a multiple of 0.5 (e.g. 2.25).

- **Weekly study plan (US-7):**
The program only creates the plan when modules are selected, the free hours are entered and at least one module has complete data. Otherwise it shows an error message and returns to the main menu:

	```python
	if len(selected_modules) == 0:
		print("No modules selected. Please add modules with option 2.")
		return

	if len(free_hours_by_day) == 0:
		print("No free hours entered. Please enter them first with option 6.")
		return

	if len(need_by_module) == 0:
		print("No module has complete data yet. "
		      "Please complete it with option 4.")
		return
	```
This prevents the plan from being created without modules, free hours or complete module data.

- **Record self-study hours (US-8):**
The program asks for which week the user wants to record self-study hours.
	```python
	week = int(week_to_record) if week_to_record.isdecimal() else -1
        if week != 0 and week not in semester_weeks:
            print(f"\nInvalid week number, please enter a whole number "
                  f"between {min(semester_weeks)} and {max(semester_weeks)}.")
	```
	This tries for an input that would present an error, here an input that would not be a integer, allowing the program to reject an invalid input.


### 3. File Processing

The application reads and writes data using files:

- **Input file:** `modules.txt` — Contains the assessment modules, one item per line in the format `ModuleName; ECTS; Description`.
	- Example:
		```
		Mathematics_1; 3; Think logically
		Statistics_1; 3; Decrypt data, get insights
		```
	- The application reads this file at startup to display the assessment modules.

- **Output file:** `selfstudy_records.txt` — Written after every recorded week (US-8) and read at program start. One line per selected module and one line per recorded week and module.
	- Example:
		```
		Your selected modules are:
		Mathematics_1

		The class hours are:
		Mathematics_1: 1.5

		Your experience level are:
		Mathematics_1: 2


		Your effective recorded self-study hours are:

		Week: 1
		Mathematics_1: 7.0

		```
	- The file keeps the module selection, the class hours, the level of the user and all recorded weeks between two program runs.

- **Output file:** `progress_week_WW.png` — The bar chart exported in US-9, WW is the chosen week.

## ⚙️ Implementation

### Technology
- Python 3.12 minimum
- Environment: Visual Studio Code (VS Code)
- One external library for the chart: matplotlib 3.11 or higher

### 📂 Repository Structure
```text
Basel_PT_Team_A/
├── main.py             	# main program logic (console application)
├── marine.py           	# US-1, US-2, US-8
├── marcela.py          	# US-5, US-6, US-7
├── tahir.py            	# US-3, US-4, US-9
├── modules.txt         	# assessment modules (input data file)
├── meeting-notes.md    	# our notes, deadlines and objectives for the duration of the project
└── README.md           	# project description and milestones
```

### How to Run
1. Open the repository in **VS Code**
2. Open the **Terminal**
3. Install the chart library, version 3.11 or higher (only the first time):
	```bash
	pip3 install --upgrade matplotlib
	```
4. Run:
	```bash
	python3 main.py
	```

### Libraries Used

- Standard library
- External matplotlib library, used for the bar chart in US-9
- Datetime library, used for the semester weeks in US-8

### Use of AI

We used an AI assistant (Claude and ChatGPT) as a sparring partner, as allowed by the project guidelines: to understand the course slides, to check our user stories and acceptance criteria against the template, the lecturers feedback, to correct our English and to review our code with AI against the guide lines. The ideas, decisions and examples are our own and we write all code ourselves.

## 👥 Team & Contributions

| Name       | Contribution                                 |
|------------|----------------------------------------------|
| Marine     | US-1, US-2 and US-8                          |
| Marcela    | US-5, US-6 and US-7                          |
| Tahir      | US-3, US-4 and US-9 (frame in main menu)     |


## 🤝 Contributing

- Use this repository as a starting point by importing it into your own GitHub account.  
- Work only within your own copy — do not push to the original template.  
- Commit regularly to track your progress.

## 📝 License

This project is provided for **educational use only** as part of the Programming Foundations module.  
MIT License

## 📝 Our assumptions and sources

1 ECTS equivalent to approx. 30 hours of work

| No. | Module | ECTS | Description |
|-----|-------|------|-----------:|
| 1 | Mathematics_1 | 3 | Think logically |
| 2 | Statistics_1 | 3 | Decrypt data, get insights |
| 3 | Principles_of_Management | 6 | Recognize organizational structures, shape and manage companies |
| 4 | Digital_Business | 6 | Gain an overall view, get to know key technologies |
| 5 | Programming_Foundations | 6 | Learn to code, discover the world of 0s and 1s |


Module weight -> Module overview BSc Business Information Technology part time, URL: https://www.fhnw.ch/++api++/de/wirtschaft/studium/angebot/studiengaenge/media/web_bit_cur25_moduluebersicht_tz.pdf/@@inline-file/file 
Structure of the year -> "Jahresstruktur 2025 bis FS 2031_Start Curriculum25", URL: https://fhnw365.sharepoint.com/sites/inside-HSW-Stud/Freigegebene%20Dokumente/Forms/AllItems.aspx?csf=1&web=1&e=BOKMeT&CID=edd24bad%2Daca8%2D4a72%2D8ee6%2D47d8fdc24d5f&FolderCTID=0x012000223CD24C15B3F34CBC643E657E20FD95&id=%2Fsites%2Finside%2DHSW%2DStud%2FFreigegebene%20Dokumente%2FTermine%2FDeutsch 