from StatePattern import SpaceshipGame

# assert means check that this is true before continuing
# Test a new game before it starts.
game = SpaceshipGame()
assert type(game.state).__name__ == "NewGame"
assert game.hp == 50
assert game.stage is None

game.take_damage(10)
game.clear_stage()
assert game.hp == 50
assert game.stage is None
assert type(game.state).__name__ == "NewGame"
print("New game checks passed.")

# Start the game and test the HP boundary.
game.start()
assert game.stage == 1
assert type(game.state).__name__ == "NormalCondition"

game.take_damage(34)
assert game.hp == 16
assert type(game.state).__name__ == "NormalCondition"

game.take_damage(1)
assert game.hp == 15
assert type(game.state).__name__ == "InDanger"

# Clear a stage while in danger, then check that start does nothing.
game.clear_stage()
assert game.stage == 2
assert type(game.state).__name__ == "InDanger"

game.start()
assert game.stage == 2
assert game.hp == 15
assert type(game.state).__name__ == "InDanger"
print("Normal condition and danger checks passed.")

# Reach defeat and check that it ignores further actions.
game.take_damage(15)
assert game.hp == 0
assert type(game.state).__name__ == "GameDefeat"

game.clear_stage()
game.take_damage(10)
game.start()
assert game.stage == 2
assert game.hp == 0
assert type(game.state).__name__ == "GameDefeat"
print("Defeat checks passed.")

# Use a fresh game to test all three stages and victory.
game = SpaceshipGame()
game.start()

game.clear_stage()
assert game.stage == 2
assert type(game.state).__name__ == "NormalCondition"

game.clear_stage()
assert game.stage == 3
assert type(game.state).__name__ == "NormalCondition"

game.clear_stage()
assert game.stage == 3
assert type(game.state).__name__ == "GameVictory"

game.take_damage(50)
game.clear_stage()
game.start()
assert game.hp == 50
assert game.stage == 3
assert type(game.state).__name__ == "GameVictory"
print("Victory checks passed.")

print("All checks passed.")