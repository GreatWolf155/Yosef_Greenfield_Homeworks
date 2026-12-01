class GameState: # default responses to unusable actions
    def start(self, game):
        pass
    def clear_stage(self, game):
        pass
    def take_damage(self, game, damage):
        pass