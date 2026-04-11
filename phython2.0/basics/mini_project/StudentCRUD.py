def add_student():
    try:
        name = input("Enter name ")
        age = int(input("Enter age "))
        marks = int(input("Enter marks "))

        # creating unique id
        new_id = 1
        try:
            with open("student.txt", "r") as f:
                lines = f.readlines()
                if lines:
                    last_list = lines[-1]
                    last_id = int(last_list.split(",")[0])
                    new_id = last_id + 1

        except FileNotFoundError:
            print("File not found")

        with open("student.txt", "a") as f:
            f.write(f"\n{new_id},{name},{age},{marks}")
        print("Added successfully")

    except ValueError:
        print("Value error")
    except FileNotFoundError:
        print("File not found")


def view_student():
    try:
        with open("student.txt", "r") as f:
            data = f.read()
            if data == "":
                print("No Records ")
            else:
                print("----Student Data-----")
                print(data)
    except FileNotFoundError:
        print("File not found")


def search_student():
    try:
        search_id = input("Enter Student id to be searched ")
        found = False
        with open("student.txt", "r") as f:
            for line in f:
                sid, name, age, marks = line.strip().split(",")
                if sid==search_id:
                    print("Records......")
                    print(f"ID:{sid}\nName:{name}\nAge:{age}\nMarks:{marks}")
                    found=True
            
            if not found:
                print("No record found")
    except FileNotFoundError:
        print("File not found")


def delete_student():
     try:
        target_id = input("Enter ID to be deleted ")
        found = False

        with open("student.txt", "r") as f:
            lines = f.readlines()

        with open("student.txt", "w") as f:

            for line in lines:
                sid = line.strip().split(",")[0]
                if sid != target_id:
                    f.write(line)
                else:
                    found = True

            if found:
                print("Records Deleted Successfully")
            else:
                print("Record not found")

     except FileNotFoundError:
        print("File not found ")


def update_student():
      try:
        target_id = input("Enter ID to be Updated ")
        found = False

        with open("student.txt", "r") as f:
            lines = f.readlines()

        with open("student.txt", "w") as f:
            for line in lines:
                sid, name, age, marks = line.strip().split(",")
                if sid == target_id:
                    print("--Old Records--")
                    print(f"Name:{name}\nAge:{age}\nMarks:{marks}")

                    new_name = input("Enter new name")
                    new_age = int(input("Enter new age "))
                    new_marks = int(input("Enter new marks "))

                    f.write(f"{sid},{new_name},{new_age},{new_marks}\n")

                    found = True
                    print("Updated")
                else:
                    f.write(line)
            
            if not found:
                print("Student Record Not Found")

      except FileNotFoundError:
        print("")


def main():
    while True:
        print("\n------Student CRUD app-------")
        print("1. Add student")
        print("2. View student")
        print("3. Search student")
        print("4. Delete student")
        print("5. Update student")
        print("6. Exit")

        choice = int(input("Enter your choice "))

        if choice == 1:
            add_student()
        elif choice == 2:
            view_student()
        elif choice == 3:
            search_student()
        elif choice == 4:
            delete_student()
        elif choice == 5:
            update_student()
        elif choice == 6:
            print("Exiting......")
            break
        else:
            print("Invalid choice ")


main()

