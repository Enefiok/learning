tasks= []
def To_Do_list():
    try:
        options = ["Add new task","View all task","Remove","Exit"]
        for p in range(len(options)):
            print(f"{p+1}.{options[p]}")
        choice = input("Enter a number of choice(1,2,3,4): ")
        choice = int(choice)
        if choice == 1:
            new = input("Enter task name: ")
            print(f"{new} has been added succesfully")
            print()
            tasks.append(new)
        elif choice == 2:
            if not tasks:
                print("Tasks is Empty(Add a new task)!")
                print()
            else:
                for i in range(len(tasks)):
                    print(f"{i+1}.{tasks[i]}")
                print()
        elif choice == 3:
            for i in range(len(tasks)):
                print(f"{i+1}.{tasks[i]}")
            while True:
                try:
                    rem = input("Enter tasks to remove(1,2,.....): ")
                    rem =int(rem)
                    if rem > len(tasks):
                        print("Number is out of range")
                        continue
                    else:
                        remove = tasks[rem-1]
                        tasks.remove(tasks[rem-1])
                        for i in range(len(tasks)):
                            print(f"{i+1}.{tasks[i]}")
                        print(f"{remove}, has been remove succesfully")
                        print()
                        break
                except ValueError:
                    print("Error: Invalid input!")
                    continue
        elif choice == 4:
            print("Byeeeeeeeeeeeee for now you idiot!")
            return False
        else:
            print("Number is out of range")
    except ValueError:
        print("Error: invalid input!")
        print()
        return 10


        
while True:
    if To_Do_list() == False:
        print()
        break
    elif To_Do_list() == 10:
        continue
    # elif To_Do_list() == 3:
    #     continue
        
