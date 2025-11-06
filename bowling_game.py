class BowlingGame:
    def __init__(self):
        self.rolls = []
    
    def roll(self, pins):
        self.rolls.append(pins)
    
    def is_spare(self, roll_index):
        return self.rolls[roll_index] + self.rolls[roll_index + 1] == 10
    
    def spare_bonus(self, roll_index):
        return self.rolls[roll_index + 2]
    
    def score(self):
        total = 0
        roll_index = 0
        
        for frame in range(10):
            if self.is_spare(roll_index):
                total += 10 + self.spare_bonus(roll_index)
                roll_index += 2
            else:
                total += self.rolls[roll_index] + self.rolls[roll_index + 1]
                roll_index += 2
        
        return total