# TO-DO LIST

tasks = []

try:
    with open("doc.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            tasks.append(line[:-1])
except FileNotFoundError:
    print("\n\x1b[32m-------- New file created. --------\x1b[0m")

def add_task():    
    while True:
        new_task = input("\nPlease add a new task (Enter 0 to finish):\n> ")
        if new_task == "0":
            print("\n\x1b[31mBack to main menu.\x1b[0m")
            break
        elif new_task == "":
            print("Please enter a new task you wish to add.")
            continue
        else:
            tasks.append(new_task)
            print(f"\n\x1b[32m'{new_task.capitalize()}' successfully added to your list of tasks!\x1b[0m")

def view_tasks():
    print("\nTo do:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task.capitalize()}")

def delete_task():
    print("\nExisting tasks:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task.capitalize()}")

    while tasks:
        try:
            del_index = int(input("\nPick a task index to delete or enter 0 to go back:\n> "))
            if abs(del_index) > len(tasks):
                print(f"\nChoose a valid number (Between 1 and {len(tasks)}).")
                continue
            elif del_index == 0:
                print("\n\x1b[31mBack to main menu.\x1b[0m")
                break
            else:
                deleted_task = tasks.pop(abs(del_index)-1)
                print(f"\nYou have \x1b[31mdeleted\x1b[0m '{deleted_task}' from your list.")
                print("\nUpdated list:")
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task.capitalize()}")
        except ValueError:
            print("\nPlease enter a valid number.")
    else:
        print("\x1b[31mYour list is now empty.\x1b[0m")

def main():

    print("\nWelcome to your to-do list!\n" \
            "\nMenu:\n" \
            "1. View existing tasks\n" \
            "2. Add new task\n" \
            "3. Delete task\n" \
            "0. Exit program")
    
    while True:        
        option_input = input("\nWhat would you like to do?\n> ")

        if option_input == "0":
            print("\nGoodbye!")
            break

        elif option_input == "1":
            if not tasks:
                print("\n\x1b[31m-------- No tasks to show at this time. --------\x1b[0m")
            else:
                view_tasks()

        elif option_input == "2":
            add_task()

        elif option_input == "3":
            if not tasks:
                print("\n\x1b[31m-------- No tasks to delete at this time. --------\x1b[0m")
            else:
                delete_task()

        else:
            print(f"\n\x1b[31m-------- '{option_input}' is not a valid option. --------\x1b[0m")

    with open("doc.txt", "w+") as f:
        for element in tasks:
            f.write(f"{element}\n")

if __name__ == "__main__":
    main()

    