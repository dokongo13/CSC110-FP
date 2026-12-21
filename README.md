# CSC110-FP
## Code:
We designed an assignment tracker to help students manage their school work. The assignment tracker allows students to: 

**1. Add assignments** 

**2. Remove assignments**

**3. Display the assignments of a specific course**

**4. Sort assignments by due date**

**5. Grab the nearest assignment**

Our code consists of 8 functions, including the main function. First, we started by importing three modules; datetime, pprint and json. We used the datetime module to save the date as a date object in python to be able to sort it. We used the pretty print module to print our nested dictionary in a clean readable format. Finally, we used the json module to save our dictionary as json data and reopen it whenever the code is run again. For the function, we defined:

**Add_assignment()** which takes the course name, assignment name and assignment’s due date from the user, adds them to the assignments dictionary and pretty prints it. We used a while loop to give the user the opportunity to add as many assignments as they want until they quit.

**Remove_assignment()** which takes the course name and assignment name from the user, deletes the assignment and pretty prints the edited assignments dictionary. Again, we used a while loop to give the user the opportunity to delete as many assignments as they want until they quit.

**print_course_specifically()** which takes the course name from the user and prints all the assignments found for that course. So if the user has more than one assignment for one course, they can display all the assignments for that course. And again, we used a while loop for the same reasons above.

**sort_assignments()** which converts the nested assignments dictionary into a list of tuples, converts the date string into a date object in python, sorts the assignments according to their due date and pretty prints the sorted list. This time we used a for loop to iterate through items in the dictionary.

**grab_nearest_assignment()** which converts the nested assignments dictionary into a list of tuples, converts the date string into a date object in python, sorts the assignments according to their due date and pretty prints the first item in the list. Again, we used a for loop to iterate through items in the dictionary.

**save_to_json()** which opens a file in writing mode, converts the assignments dictionary into json format, saves it in the opened file and closes it. Saving the dictionary is really important to avoid writing the same assignments all over again.

**reopen_to_json()** which reopens the saved json file and returns the assignments dictionary which is then provided as an argument in the previous functions.

**main()** which is the function responsible for running the whole program. It starts by reopening the json file, then it provides the user with a menu to pick how they want to interact with the assignment tracker. The menu consists of:
1. Add assignment
2. Remove assignment
3. Print specific course
4. Sort assignments
5. Grab nearest assignment
6. Save to JSON file
   
According to the user’s input a specific function that we defined above will be called. At the end, the user can quit the whole program and their assignments dictionary will be automatically saved and displayed to them.

## Instructions:
### How to use assignment tracker

- Open assignment tracker known as EDITS.py in Thonny.
- Press play.
- If available an old JSON file attached to a previous session with the assignment tracker will be opened.
- Type 1 and press enter into shell where input asks “Choose an option (1-6)(Q for quit)”.
- Enter a class code after being asked for one e.g. FRN120.
- Enter name of assignment being asked for an assignment e.g. Oral exam.
- Enter a date in the format of “YYYY-MM-DD” exactly e.g. 2026-01-07.
- You will be given the option to add another assignment for another class. 
- Continue adding course codes followed by assignments until you have entered all your desired assignments.
- When done enter Q  to quit when asked “What class would you like to enter an assignment for? (Q to quit):”.
- Enter 2 into shell where input asks “Choose an option (1-6)(Q for quit)”.
- To remove an assignment start by entering the course code e.g. FRN120.
- To remove assignment type in name of assignment into shell after “Which assignment for FRN120?” Oral exam.
- Assignment is removed.
- When done enter Q  to quit when asked “What class would you like to enter an assignment for? (Q to quit):”.
- Want to print for a specific course’s assignments? Enter 3 after “Choose an option (1-6)(Q for quit):“. 
- Type in name of specific course code e.g. ENG 280.
- Any assignments saved with that course code will come up if there is none you will be told so.
- When done enter Q  to quit when asked “What specific course would you like to see your assignments for? (Q for quit):”.
- Enter 4 after ”Choose an option (1-6)(Q for quit):”.
- Assignments are printed in a Sorted to do list.
- When done enter Q  to quit when asked “What specific course would you like to see your assignments for? (Q for quit):”.
- Enter 5 when asked to choose an option.
- Most urgent assignment comes up. 
- It is printed.
- Enter 6 after  “Choose an option (1-6)(Q for quit)”.
- This saves changes as a JSON file that can be reopened later.
- Done with an assignment tracker? Enter Q.
- The final to-do list is printed out and the program is ended.
