# File: homework.py

from secrets import choice


class Homework:
    def __init__(self, name, due_date, minutes):
        self.name = name
        self.due_date = due_date
        self.minutes = self.validate_minutes(minutes)

    def validate_minutes(self, minutes):
        if minutes < 0:
            print("Time cannot be negative. Setting to 0.")
            return 0
        return minutes

    def display(self):
        print(f"Assignment: {self.name} | Due: {self.due_date} | Time: {self.minutes} mins")

class Algebra(Homework):
    def __init__(self, name, due_date, minutes, equations):
        super().__init__(name, due_date, minutes)
        self.equations = equations

    def display(self):
        print(f"Algebra: {self.name} | Due: {self.due_date} | {self.minutes} mins | To solve: {self.equations} equations")

class Physics(Homework):
    def __init__(self, name, due_date, minutes, formulas):
        super().__init__(name, due_date, minutes)
        self.formulas = formulas

    def display(self):
        print(f"Physics: {self.name} | Due: {self.due_date} | {self.minutes} mins | Memorize: {self.formulas}")
