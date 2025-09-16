def add_task(task_list,task):
    task_list.append(task)
    print(f"Task {task} added successfully!")

def show_task(task_list):
    if not task_list:
        print("No task available")
    else:
        print("Your To-Do list")
        for i,task in enumerate(task_list,start=1):
            print(f"{i}.{task}")
def remove_task(task_list,index):
    if 0 <= index < len(task_list):
        remove = task_list.pop(index)
        print(f"Task {remove} removed!")
    else:
        print("Invalid Task Numbers..")
def main():
    tasks = []
    while True:
        print("\n===TO-DO List Menu===")
        print("1.Add Tasks")
        print("2.Show Tasks")
        print("3.Remove Tasks")
        print("4.Exit")

        choice = input("Enter your choice...")
        if choice == '1':
            task = input("Enter your task:")
            add_task(tasks,task)
        elif choice == '2':
            show_task(tasks)
        elif choice == '3':
            show_task(tasks)
            if tasks:
                try:
                    num = int(input("Enter task number to remove "))-1
                    remove_task(tasks,num)
                except ValueError:
                    print("Please enter valid number:")
        elif choice == '4':
            print("Exiting Goodbye...")
            break
        else:
            print("Invalid choice, Try again")
main()