import pytest
from bowling_game import BowlingGame

# TDD Todo List for Bowling Game
# 
# Test cases to implement (in order of complexity):
# 
# [X] Gutter game - all rolls miss (score = 0)
# [X] All ones - hit 1 pin each roll (score = 20)
# [X] One spare - knock down all pins in 2 rolls of a frame
# [X] One strike - knock down all pins in first roll of a frame
# [X] Perfect game - all strikes (score = 300)
# [X] 10th frame special cases:
#     [X] Spare in 10th frame gets bonus roll
#     [X] Strike in 10th frame gets 2 bonus rolls
# 
# Remember: Red -> Green -> Refactor
# Write the simplest test first, make it pass, then refactor if needed
#
# Note: Multiple spares/strikes are covered by single cases + perfect game

@pytest.fixture
def player():
    class BowlingGamePlayer:
        def __init__(self):
            self.game = BowlingGame()
        
        def roll_many(self, rolls, pins):
            for _ in range(rolls):
                self.game.roll(pins)

        def roll_spare(self):
            self.game.roll(5)
            self.game.roll(5)

        def roll_strike(self):
            self.game.roll(10)

        def roll_one(self, pins):
            self.game.roll(pins)

        def score(self):
            return self.game.score()

    return BowlingGamePlayer()
    

def test_gutter_game(player):
    player.roll_many(20, 0)

    assert player.score() == 0
    
def test_all_ones(player):
    player.roll_many(20, 1)

    assert player.score() == 20

def test_one_spare(player):
    player.roll_spare()
    player.roll_one(3)
    player.roll_many(17, 0)

    assert player.score() == 16

def test_one_strike(player):
    player.roll_strike()
    player.roll_one(3)
    player.roll_one(4)
    player.roll_many(16, 0)

    assert player.score() == 24

def test_perfect_game(player):
    player.roll_many(12, 10)

    assert player.score() == 300

def test_spare_in_tenth_frame(player):
    player.roll_many(18, 0)
    player.roll_spare()
    player.roll_one(5)

    assert player.score() == 15

def test_strike_in_tenth_frame(player):
    player.roll_many(18, 0)
    player.roll_strike()
    player.roll_one(3)
    player.roll_one(6)

    assert player.score() == 19