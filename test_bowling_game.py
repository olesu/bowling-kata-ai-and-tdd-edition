from bowling_game import BowlingGame

# TDD Todo List for Bowling Game
# 
# Test cases to implement (in order of complexity):
# 
# [ ] Gutter game - all rolls miss (score = 0)
# [ ] All ones - hit 1 pin each roll (score = 20)
# [ ] One spare - knock down all pins in 2 rolls of a frame
# [ ] One strike - knock down all pins in first roll of a frame
# [ ] Perfect game - all strikes (score = 300)
# [ ] 10th frame special cases:
#     [ ] Spare in 10th frame gets bonus roll
#     [ ] Strike in 10th frame gets 2 bonus rolls
# 
# Remember: Red -> Green -> Refactor
# Write the simplest test first, make it pass, then refactor if needed
#
# Note: Multiple spares/strikes are covered by single cases + perfect game

def test_gutter_game():
    game = BowlingGame()
    for _ in range(20):
        game.roll(0)

    assert game.score() == 0
    