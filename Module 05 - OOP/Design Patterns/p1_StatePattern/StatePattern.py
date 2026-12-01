"""
Implement the State pattern for a spaceship game.
The game has five states:
    1. new game
    2. spaceship in danger
    3. spaceship in normal condition
    4. game over (defeat)
    5. game over (victory)
Assume the spaceship starts with 50 hit points and the game has three stages.
Create the states and transition between them based on the spaceship’s hit points and the current stage of the game.
"""

from abc import ABC, abstractmethod
from states.new_game import NewGame


# self.state just means whatever state the game is currently in
class SpaceshipGame:
    def __init__(self):
        self.state = NewGame() # default state when creating a game object
        self.stage = None
        self.hp = 50

    def take_damage(self, damage):
        self.state.take_damage(self, damage)

    def clear_stage(self):
        self.state.clear_stage(self) # once a game is started, the stage can be cleared in either NormalCondition or InDanger

    def start(self):
        self.state.start(self) # uses the NewGame object, and the start method inside of it

