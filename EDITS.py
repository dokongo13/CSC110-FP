import datetime as dt
import pprint as pp
import json

assignments = {} # Assigns an empty dictionary to assignments.

def Add_Assignment(assignments):
    """Takes assignment information from the user, adds it to the dictionary and prints it"""
    
    while True:
        
        course = input("What class would you like to enter an assignment for? (Q to quit): ").upper().strip()
        # Takes the class name from the user, converts all letters to uppercase and removes all spaces.
        
        if (course.upper() == "Q"): # Allows the user to quit.
            break
            
        # If the course doesn't already appear, add it.
        if course not in assignments.keys():
            assignments[course] = {} # No assignments for this course yet.
            
        assignment = input(f"Which assignment for {course}? ")
        
        # If statement to ensure that the user enters date correctly.
        while True:
            date_string = input(f"Enter the due date (YYYY-MM-DD) for {assignment}: ")
            if len(date_string) != 10 or date_string[4] != "-" or date_string[7] != "-" or not date_string[0:4].isdigit() or not date_string[5:7].isdigit() or not date_string[8:10].isdigit() or int(date_string[5:7]) not in range(1, 13) or int(date_string[8:10]) not in range(1, 32):
                # Makes sure that the date length is equal to 10, the year, month and day are seperated by "-" and are digits, and the months are between 1 to 12 and days between 1 to 31.
                # According to online search this is the format to embolden "\033[1m".
                print(f"\033[1mERROR\033[0m, date format must be typed exactly \033[1mYYYY-MM-DD\033[0m such as 2026-06-01. Date must also have valid month and day!")
            else:
                break
            
        assignments[course][assignment] = date_string
        # Saves the date as a string in the dictionary.
        
    print("YOUR NEW TODO LIST:")
    pp.pprint(assignments) # Pretty prints the dictionary.

        
def Remove_Assignment(assignments):
    """Removes assignments according to the user's input and prints the new dictionary"""
    while True:
        
        course = input("What class would you like to remove an assignment from? (Q to quit): ").upper().strip()
        
        if (course.upper() == "Q"):
            break # Stops the loop when the user enters "q" or "Q".
        
        if course not in assignments.keys(): # Makes sure the course is in the dictionary.
            print(f"You don't have any assignments for {course}")
            continue
        
        assignment = input(f"Which assignment for {course}? ")        
     
        if assignment not in assignments[course].keys(): # Makes sure the assignment is in the dictionary.
            print("No such assignment")
            continue
    
        else:
            del assignments[course][assignment] # Removes the assignment from the dictionary.
            print(f"Removed {assignment} from {course}.")
        
    print("YOUR NEW TODO LIST:")
    pp.pprint(assignments)

def print_course_specifically(assignments):
    """Takes the course name from the user and prints all the assignment under this specific course"""
    
    # While true loop allows the user to ask for specific course until they quit.
    while True:
        course = input("What specific course would you like to see your assignments for? (Q for quit)").upper().strip()
        if (course.upper() == "Q"):
            break
        elif course in assignments.keys():
            print(assignments[course]) # Prints course assignmnents for selected course.
        else:
            print(f"You have no assignment for {course}")
            
def sort_assignments(assignments):
    """Converts the nested dictionary into list of tuples then sorts the assignments according to due date"""
    tuple_list = [] # Creates an empty list.
    
    for course, assignment in assignments.items(): # Iterates through the outer dictionary (courses and assignments).
        for assignment, due_date in assignment.items(): # Iterates through the inner dictionary (assignments and due date).
            tuple_list.append((course, assignment, due_date)) # Creates a tuple list in this format and appends it to tuple_list.
    
    by_due_date = sorted(tuple_list, key=lambda item: dt.date.fromisoformat(item[2])) # Sorts tuple_list by the due date and assigns it to by_due_date.
     # lambda creates a small one-line function and tells sorted to use the third item after converting it to date object in python.
     
    print("YOUR SORTED TODO LIST:")
    pp.pprint(by_due_date, width = 80) # Prints by_due_date and sets the max line width to 80 characetrs.
    
        
def grab_nearest_assignment(assignments):
    """Sorts the assignments in the dictionary by the due date and grabs the nearset assignment"""
    
    tuple_list = [] # Creates an empty list.
    
    for course, assignment in assignments.items(): # Iterates through the outer dictionary.
        for assignment, due_date in assignment.items(): # Iterates through the inner dictionary.
            tuple_list.append((course, assignment, due_date)) # Creates a tuple list in this format and appends it to tuple_list.
    
    by_due_date = sorted(tuple_list, key=lambda item: dt.date.fromisoformat(item[2])) # Sorts tuple_list by the due date item.
    
    print("YOUR NEAREST ASSIGNMENT IS:")
    print(by_due_date[0]) # Prints the first item in by_due_date.

def save_to_json(assignments, filename = "todo.json"):
    """Saves the dictionary as a json file"""
    
    with open(filename, "w") as file: # Opens a file in writing mode and closes it when the code block is finished.
        json.dump(assignments, file, indent=4) # Converts the assignments dictionary into json format.
        print("Your assignment to-do list has been saved to JSON.")

def reopen_to_json(filename="todo.json"):
    """Reopens the saved json file"""
    with open(filename, "r") as file: # Opens a file in reading mode and closes it when the code block is finished.
        assignments = json.load(file) # Loads the json file and assigns it to assignments.
        print(f"Here is your assignment list {assignments}")
        return assignments

def main():
    """Starts by opening the saved json file and gives the user the option to add, remove, print, sort and grab an assignment"""
    
    assignments = reopen_to_json() # Calls reopen_to_json and assigns the returned value to assignments.
    
    while True:
        print("\n---- ASSIGNMENT TRACKER TO DO LIST MENU -----")
        print("1. Add assignment")
        print("2. Remove assignment")
        print("3. Print specific course")
        print("4. Sort assignments")
        print("5. Grab nearest assignment")
        print("6. Save to JSON file")
        # Prints the above menu to the user.
        
        x = input("Choose an option (1-6)(Q for quit): ").strip()
            
        if (x.upper() == "Q"): # Quits the loop and automatically saves the dictionary as json file.
            save_to_json(assignments)
            print(f"Here is your final assignment list {assignments}")
            print("Goodbye!")
            break
        elif x == "1": # Calls the following function when the user enters 1.
            Add_Assignment(assignments)
        elif x == "2": # Calls the following function when the user enters 2.
            Remove_Assignment(assignments)
        elif x == "3": # Calls the following function when the user enters 3.
            print_course_specifically(assignments)
        elif x == "4": # Calls the following function when the user enters 4.
            sort_assignments(assignments)
        elif x == "5": # Calls the following function when the user enters 5.
            grab_nearest_assignment(assignments)
        elif x == "6": # Calls the following function when the user enters 6.
            save_to_json(assignments)
 
            
        else:
            print("Invalid choice. Please enter a number between 1 and 6")
        

if __name__ == "__main__":
    main()