from states.game_state import GameState


class PlayingState(GameState): # inherits from GameState - can use the methods defined in GameState
    def clear_stage(self, game):
        if game.stage == 3:
            from states.game_victory import GameVictory
            game.state = GameVictory()
            print("Congratulations! You won!")
        else:
            game.stage+=1

    def take_damage(self, game, damage):
        game.hp -= damage
        if game.hp <= 0:
            from states.game_defeat import GameDefeat
            game.state = GameDefeat()
        elif game.hp <= 15:
            from states.in_danger import InDanger
            game.state = InDanger()
        else:
            from states.normal_condition import NormalCondition
            game.state = NormalCondition()  # healing items? just do damage but negative amount