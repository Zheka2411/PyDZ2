class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class StudentController:
    def __init__(self):
        self.students = []

    def _load_data(self):
        pass

    def _save_data(self):
        pass

    def add_student(self, name, age):
        student = Student(name, age)
        self.students.append(student)
        self._save_data()

    def show_all(self):
        for student in self.students:
            print(f"Name: {student.name}, Age: {student.age}")

    def run(self):
        self._load_data()
        while True:
            command = input("Enter command (add/show/exit): ")
            if command == "add":
                name = input("Enter name: ")
                age = int(input("Enter age: "))
                self.add_student(name, age)
            elif command == "show":
                self.show_all()
            elif command == "exit":
                break
            else:
                print("Unknown command")
if __name__ == "__main__":
    controller = StudentController()
    controller.run()