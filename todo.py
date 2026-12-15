def add():
    task = input("Name a task you have for the today!: ")
    try:
        with open("task.txt", "r") as numcode:
            numcodeList = numcode.readlines()
    except FileNotFoundError:
        print("There is no File!\n")
        return None
    
    with open("task.txt", "a") as file:

        file.write(f"{len(numcodeList) + 1}. {task}\n")

    print("Added to tasks!")

def view():
    #Reading the file
    try:
        with open("task.txt", "r") as file:
            taskContent = file.read()
            if taskContent:
                print("--- To-Do List ---")
                print(taskContent)
            else:
                print("There are no tasks!")
                print()
    except FileNotFoundError:
        print("There is no File!\n")
        

def remove():
        
    try:
        with open("task.txt", "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("The file doesn't exist yet")
        return None
        
    try:
        removed_task = int(input("Enter the number corresponding to the task that you want to remove: "))
        if removed_task > len(lines) or removed_task == 0:
            raise ValueError
    except ValueError:
        print("That is not a valid number!\n")
        return None

    with open("task.txt", "w") as file:
        count = 1
        for line in lines: # iterates through each line in the program
            actual_num = line.split(maxsplit=1)[0].strip() # assigns to the number
            actual_word = line.split(maxsplit=1)[-1].strip() # assigns to the actual task

            if int(actual_num.rstrip(".")) != removed_task:
                file.write(f"{count}. {actual_word}\n")
                count += 1
                
    print(f"Removed {removed_task} from the task list.")



def edit():
    try:
        with open ("task.txt", "r") as file:
                edit_lines = file.readlines()
    except ValueError:
        print("No such file exists!\n")
        return None
    try:
        edited_num = int(input("Enter the number corresponding to the task that you want to edit?: "))
        if edited_num > len(edit_lines) or edited_num == 0:
            raise ValueError()
    except ValueError:
        print("That is not a valid number!\n")
        return None
    
    edited_text = input("What would you like to replace the task with: ")
        
    edit_lines[edited_num - 1] = str(edited_num) + ". " + edited_text + "\n"
    
    with open("task.txt", "w") as f:
        f.writelines(edit_lines)
        
    print("Task Changed!\n")

    

def main():
    while True: 
        print("TODO LIST")
        print()
        print("1. Add Task\n2. View Tasks\n3. Remove Task\n4. Edit task\n5. Quit")
        try:
            choice = int(input("What would you like to pick?: "))
            print()
            if choice == 1:
                add()
            elif choice == 2:
                view()
            elif choice == 3:
                remove()
            elif choice == 4:
                edit()
            elif choice == 5:
                break
        except ValueError:
                    print("That is not a valid option!\n")
        
        
        

if __name__ == "__main__":
    main()
