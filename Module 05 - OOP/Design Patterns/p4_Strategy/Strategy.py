"""
Build a data structure that holds an array of integers and its statistics:
    1. array length
    2. number of positive integers
    3. number of negative integers
    4. average
Create one class that sorts the array using any method you choose, and another class that doubles every element in the array.
Use the Strategy pattern to perform these operations on the array.
Call the sorting operation first, then switch to the doubling operation.
"""

from abc import ABC, abstractmethod


class ArrayStats:
    def __init__(self, array, strategy):
        self.array = array
        self.strategy = strategy
        self.update_stats()

    def update_stats(self):
        self.length = self.array.size
        self.numpos = self.array[self.array > 0].size
        self.numneg = self.array[self.array < 0].size
        self.average = self.array.mean()

    def set_strategy(self, strategy):
        self.strategy = strategy

    def apply_strategy(self):
        self.array = self.strategy.apply(self.array)
        self.update_stats()

