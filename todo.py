import os
import csv

def main():

    # Initializes the .csv file, which the tasks would be saved to.
    initialize_file()
    while True:
        usr = input("\nWelcome to the To-Do list CLI app!\nPick an operation mode: Add(A), Read(R), Delete(D), Exit(E): ").lower()

        # Checks for user input.
        while not(usr == 'a' or usr == 'r' or usr == 'd' or usr == 'e'):
            print("Please enter a valid operation mode.")
            usr = input().lower()

        # Implements functionality so the program would exit.
        if usr == 'e':
            print("Thanks for coming by! :D")
            break

        # Enters append mode.
        if usr == 'a':
            append_task()
        # Enters reading mode.
        elif usr == 'r':
            read_task(False)
        elif usr == 'd':
            delete_task()

# Defines the function intialize_file, so a file would be created if this is the first time the user-
# enters the program
def initialize_file():
    # Writes the db file for the first time.
    if not (os.path.exists("list.csv")):
        file = open("list.csv", "w")
        writer = csv.DictWriter(file, fieldnames=["index", "task"])
        # Writes the header.
        writer.writeheader()
        file.close()

# Defines the append_task function, via which the user can add tasks to their list.
def append_task():
    tasks = read_task(True)
    next_index = len(tasks)

    with open("list.csv", "a") as file:
        writer = csv.DictWriter(file, fieldnames=["index","task"])
        addtask = input("Enter your task: ")
        writer.writerow({"index": next_index, "task": addtask})
        print("Task added ✅")

# Defines the read task, via which we can read the avdoeailable tasks, or return a list of them.
def read_task(return_list):
    with open("list.csv", "r") as file:
        reader = csv.DictReader(file)
        # A way of fitting reader's contents in a list, helpful down the line.
        tasks = list(reader)
        # return a list of the available tasks.
        if return_list: return tasks
        if len(tasks) == 0:
            print("Hurray! No tasks!")
        else:
            for task in tasks:
                print(f"{task['index']}. {task['task']}")

# Deletes a picked task by the user.
def delete_task():
    tasks = read_task(True)
    # Checks if there are tasks to delete, if not we return.
    if len(tasks) == 0:
        print("❌ NO TASKS TO DELETE!")
        return
    else:
        for task in tasks:
            print(f"{task['index']}. {task['task']}")

    # Primes the program to delete an item.
    while True:
        delete = input("Pick the index of the task you would like to delete: ")
        if not delete.isdigit():
            print("That ain't a valid index. Try again.")
            continue
    # Checks if the index is within range.
        delete = int(delete)
        if delete < 0 or delete >= len(tasks):
            print("Index out of range. Try again.")
            continue
        break

    updated_list = []

    # Looping across tasks, to find a match.
    for task in tasks:
        if int(delete) != int(task["index"]):
            updated_list.append(task) # Creates the list with the changes.

    # Re-index and delete the task.
    with open("list.csv", "w") as file:
        writer = csv.DictWriter(file, fieldnames=["index", "task"])
        writer.writeheader()
        new_index = 0
        for row in updated_list:
            row["index"] = new_index
            new_index += 1
            writer.writerow(row)
    print("Task deleted ❌")

main()
