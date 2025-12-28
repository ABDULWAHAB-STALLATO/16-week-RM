import action
import helper
def main():
    print("Welcome to Student Record App".center(40,'-'))
    while True:
        print("1. Add Student Record")
        print("2. View Student Records")
        print("3. Search Student Record by ID")
        print("4. DELETE Student Record by ID")
        print("5. Exit")
        choice=input("Enter your choice: ")
        if choice=='1':
            name=input("Enter Student Name: ").strip().title()
            while True:
                age=int(input("Enter Student Age: "))
                if helper.valid_age(age):
                    break
                else:
                    print("Invalid age. Please enter a non-negative integer.")
            student_id=int(input("Enter Student ID: "))
            grade=input("Enter Student Grade: ").strip().upper()
            student={
                "name":name,
                "age":age,
                "student_id":student_id,
                "grade":grade
            }
            action.add_stud(student)
        elif choice=='2':
            print("STUDENT RECORDS".center(40,'-'))
            action.view()
        elif choice=='3':
            student_id=int(input("Enter Student ID to search: "))
            if action.search(student_id):
                print(f"Student with ID {student_id} found.")
            else:
                print(f"Student with ID {student_id} not found.")
        elif choice=='4':
            student_id=int(input("Enter Student ID to delete: "))
            action.delete(student_id)
            print(f"Student with ID {student_id} has been deleted if it existed.")        
        elif choice=='5':
            print("Exiting the application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()
            