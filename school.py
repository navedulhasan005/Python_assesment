import re

class SchoolManagement:
    def __init__(self):
        self.students = {}  # Dictionary to store student data
        self.id_counter = 1001  # Starting ID

    def add_student(self, name, age, grade, mobile):
        # Validate Age
        if not (5 <= age <= 18):
            return "Error: Student age must be between 5 and 18."
        
        # Validate Mobile (10 digits)
        if not (re.fullmatch(r'\d{10}', str(mobile))):
            return "Error: Mobile number must be exactly 10 digits."
        
        # Validate Grade
        if not (1 <= grade <= 12):
            return "Error: Grade must be between 1 and 12."

        student_id = self.id_counter
        self.students[student_id] = {
            "name": name,
            "age": age,
            "grade": grade,
            "mobile": mobile
        }
        
        self.id_counter += 1
        return f"Success: {name} admitted with ID {student_id}."

    def view_student(self, student_id):
        student = self.students.get(student_id)
        if student:
            print(f"\n--- Record for ID: {student_id} ---")
            for key, value in student.items():
                print(f"{key.capitalize()}: {value}")
        else:
            print("Error: Student ID not found.")

    def update_student(self, student_id, mobile=None, grade=None):
        if student_id not in self.students:
            return "Error: Student ID not found."
        
        if mobile:
            if re.fullmatch(r'\d{10}', str(mobile)):
                self.students[student_id]['mobile'] = mobile
            else:
                return "Error: Invalid mobile format. Update failed."
        
        if grade:
            if 1 <= grade <= 12:
                self.students[student_id]['grade'] = grade
            else:
                return "Error: Invalid grade. Update failed."
                
        return f"Success: Student ID {student_id} updated."

    def remove_student(self, student_id):
        if student_id in self.students:
            del self.students[student_id]
            return f"Success: Record {student_id} removed."
        return "Error: Student ID not found."

# --- Interaction Logic ---
def main():
    school = SchoolManagement()
    
    while True:
        print("\n--- School Management System ---")
        print("1. New Admission\n2. View Student\n3. Update Student\n4. Remove Student\n5. Exit")
        choice = input("Select an option: ")

        if choice == '1':
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            grade = int(input("Enter Class (1-12): "))
            mobile = input("Enter Mobile: ")
            print(school.add_student(name, age, grade, mobile))

        elif choice == '2':
            sid = int(input("Enter Student ID: "))
            school.view_student(sid)

        elif choice == '3':
            sid = int(input("Enter Student ID: "))
            print("Leave blank to keep current value.")
            mob = input("New Mobile: ")
            grd = input("New Class: ")
            print(school.update_student(sid, 
                                        mobile=mob if mob else None, 
                                        grade=int(grd) if grd else None))

        elif choice == '4':
            sid = int(input("Enter Student ID to remove: "))
            print(school.remove_student(sid))

        elif choice == '5':
            print("System Exited.")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()