import datetime as dt
import pprint as pp

assignments = {}

def Add_Assignment(assignments):
    """Takes assignment information from the user, adds it to the dictionary and prints it"""
    
    while True:
        
        course = input("What class would you like to enter an assignment for? (Q to quit): ")
        # Takes the class name from the user.
        
        if (course.upper() == "Q"):
            break
            
        # If the course doesn't already appear, add it.
        if course not in assignments.keys():
            assignments[course] = {} # No assignments for this course yet.
            
        assignment = input(f"Which assignment for {course}? ")
        
        #If statement to ensure that user enters date correctly
        while True:
            date_string = input(f"Enter the due date (YYYY-MM-DD) for {assignment}: ")
            if len(date_string) != 10 or date_string[4] != "-" or date_string[7] != "-" or not date_string[0:4].isdigit() or not date_string[5:7].isdigit() or not date_string[8:10].isdigit() or int(date_string[5:7]) not in range(1, 13) or int(date_string[8:10]) not in range(1, 32):
                #According to online search this is the format to embolden "\033[1m".
                print(f"\033[1mERROR\033[0m, date format must be typed exactly \033[1mYYYY-MM-DD\033[0m such as 2026-06-01.")
            else:
                break
            
        assignments[course][assignment] = dt.date.fromisoformat(date_string)
        #Converts the user's date input into a date object and saves it.
        
    print("YOUR NEW TODO LIST:")
    pp.pprint(assignments) #Pretty prints the assignments dictionary.

        
def Remove_Assignment(assignments):
    """Removes assignments according to the user's input and prints the new dictionary"""
    while True:
        
        course = input("What class would you like to remove an assignment from? (Q to quit): ")
        
        if (course.upper() == "Q"):
            break #Stops the loop when the user enters "q" or "Q".
        
        assignment = input(f"Which assignment for {course}? ")        
     
          
        if course in assignments.keys(): #Makes sure the course is in the dictionary.
            del assignments[course][assignment] #Removes assignment from the dictionary.
            print(f"Removed {assignment} from {course}.")
        
        else:
            print("Assignment not found.")
        
    print("YOUR NEW TODO LIST:")
    pp.pprint(assignments)

def print_course_specifically(assignments):
    while True:
        course = input("What specific course would you like to see your assignments for? (Q for quit)")
        if (course.upper() == "Q"):
            break
        elif course in assignments:
            print(f"{assignments[course]}")
        else:
            print(f"You have no assignment for {course}")
        


Add_Assignment(assignments)
Remove_Assignment(assignments)
print_course_specifically(assignments)