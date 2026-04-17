# ---------- ADD STUDENT ----------
def add_student(name, age, marks):
    try:
        new_id = 1
        try:
            with open("student.txt", "r") as f:
                lines = f.readlines()
                if lines:
                    last_line = lines[-1]
                    last_id = int(last_line.split(",")[0])
                    new_id = last_id + 1
        except FileNotFoundError:
            pass

        with open("student.txt", "a") as f:
            if new_id == 1:
                f.write(f"{new_id},{name},{age},{marks}")
            else:
                f.write(f"\n{new_id},{name},{age},{marks}")

        return "Student added successfully"

    except Exception as e:
        return "Error occurred"


# ---------- VIEW STUDENT ----------
def view_student():
    try:
        with open("student.txt", "r") as f:
            data = f.read()
            if data == "":
                return "No Records"
            return data
    except FileNotFoundError:
        return "File not found"


# ---------- SEARCH ----------
def search_student(search_id):
    try:
        with open("student.txt", "r") as f:
            for line in f:
                sid, name, age, marks = line.strip().split(",")
                if sid == search_id:
                    return f"ID:{sid}\nName:{name}\nAge:{age}\nMarks:{marks}"
        return "No record found"
    except FileNotFoundError:
        return "File not found"


# ---------- DELETE ----------
def delete_student(target_id):
    try:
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
            return "Record deleted successfully"
        else:
            return "Record not found"

    except FileNotFoundError:
        return "File not found"


# ---------- UPDATE ----------
def update_student(target_id, new_name, new_age, new_marks):
    try:
        found = False
        with open("student.txt", "r") as f:
            lines = f.readlines()

        with open("student.txt", "w") as f:
            for line in lines:
                sid, name, age, marks = line.strip().split(",")
                if sid == target_id:
                    f.write(f"{sid},{new_name},{new_age},{new_marks}\n")
                    found = True
                else:
                    f.write(line)

        if found:
            return "Updated successfully"
        else:
            return "Record not found"

    except FileNotFoundError:
        return "File not found"
    
   

def main():
    while True:
        print("\n------Student CRUD app-------")
        print("1. Add student")
        print("2. View student")
        print("3. Search student")
        print("4. Delete student")
        print("5. Update student")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input")
            continue

        if choice == 1:
            name = input("Enter name: ")
            age = int(input("Enter age: "))
            marks = int(input("Enter marks: "))
            print(add_student(name, age, marks))

        elif choice == 2:
            print(view_student())

        elif choice == 3:
            sid = input("Enter ID: ")
            print(search_student(sid))

        elif choice == 4:
            sid = input("Enter ID: ")
            print(delete_student(sid))

        elif choice == 5:
            sid = input("Enter ID: ")
            name = input("Enter new name: ")
            age = int(input("Enter new age: "))
            marks = int(input("Enter new marks: "))
            print(update_student(sid, name, age, marks))

        elif choice == 6:
            break
        else:
            print("Invalid choice")


main()