"""
Use the Template Method pattern to model a gym workout.
Every workout follows the same sequence:
    1. change into workout clothes
    2. drink water
    3. perform an exercise
    4. take a shower.
Create several workout types that each use a different exercise.
"""

from abc import ABC, abstractmethod

class WorkoutRoutine(ABC):
    def workout_structure(self):
        self.change_clothes()
        self.drink_water()
        self.exercise()
        self.shower()

    def change_clothes(self):
        print("Avoid chafing")

    def drink_water(self):
        print("Stay hydrated")

    @abstractmethod
    def exercise(self):
        pass

    def shower(self):
        print("Peachy Clean")

class SitUps(WorkoutRoutine):
    def exercise(self):
        print("Sit-up workout completed")

class PushUps(WorkoutRoutine):
    def exercise(self):
        print("Push-up workout completed")

class Squats(WorkoutRoutine):
    def exercise(self):
        print("Squat workout completed")

class BenchPress(WorkoutRoutine):
    def exercise(self):
        print("Bench press workout completed")

