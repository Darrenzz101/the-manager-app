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
