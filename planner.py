# File: planner.py
from homework import Algebra, Physics

class Planner:
    def __init__(self):
        self.assignments = [
            Algebra("Chapter 1", "Monday", 30, 15),
            Physics("Motion Lab", "Tuesday", 45, 3),
            Algebra("Chapter 2", "Wednesday", 40, 20),
            Physics("Gravity Quiz", "Thursday", 20, 5),
            Algebra("Practice Test", "Friday", 60, 30)
        ]

    def print_all(self):
        print("\n--- All Homework ---")
        if len(self.assignments) == 0:
            print("You have no homework!")
        else:
            for task in self.assignments:
                task.display()

    def total_time(self):
        total = 0
        for task in self.assignments:
            total += task.minutes
        print(f"\n Total time needed for homework: {total} minutes")

    def add_homework(self):
        print("\nWhat kind of homework?")
        print("1. Algebra")
        print("2. Physics")
        choice = input("Pick 1 or 2: ")
        name = input("Assignment name: ")
        due_date = input("Due date (e.g., Monday): ")

        try:
            minutes = int(input("How many minutes will it take?"))
        except ValueError:
            print("❌ Error: Minutes must be a number. Canceled.")
            return

        if choice == '1':
            try:
                equations = int(input("How many equations to solve? "))
                new_algebra = Algebra(name, due_date, minutes, equations)
                self.assignments.append(new_algebra)
                print("✅ Algebra added!")
            except ValueError:
                print("❌ Error: Equations must be a number. Canceled.")

        elif choice == '2':
            try:
                formulas = int(input("How many formulas to memorize? "))
                new_physics = Physics(name, due_date, minutes, formulas)
                self.assignments.append(new_physics)
                print("✅ Physics added!")
            except ValueError:
                print("❌ Error: Formulas must be a number. Canceled.")
        else:
            print("❌ Invalid choice. Returning to menu.")

    def run(self):
        while True:
            print("\n=== HOMEWORK PLANNER ===")
            print("1. View all homework")
            print("2. Add new homework")
            print("3. See total time needed")
            print("4. Quit")

            choice = input("Choose an option: ")

            if choice == '1':
                self.print_all()
            elif choice == '2':
                self.add_homework()
            elif choice == '3':
                self.total_time()
            elif choice == '4':
                print("Closing Planner. Good luck studying, Darren!")
                break
            else:
                print("❌ Please pick 1, 2, 3, or 4.")