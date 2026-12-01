from states.game_state import GameState
from states.normal_condition import NormalCondition

class NewGame(GameState): # inherits from GameState - can use the methods defined in GameState
    def start(self, game): # uses its own method instead of the one from GameState
        game.stage = 1
        game.state = NormalCondition()
    def clear_stage(self, game):
        pass