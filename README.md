# Bowling Kata

## Introduction

The Bowling kata is a classic Test-Driven Development (TDD) exercise that helps practice writing clean, well-tested code. A "kata" is a programming exercise designed to be practiced repeatedly to improve your skills, similar to martial arts kata.

The goal is to create a program that can calculate the score of a ten-pin bowling game.

## Rules of Bowling

In ten-pin bowling:

- A game consists of 10 frames
- In each frame, you have up to 2 rolls to knock down 10 pins
- **Strike**: Knocking down all 10 pins with the first roll
  - Score: 10 + the sum of the next 2 rolls
- **Spare**: Knocking down all 10 pins using both rolls in a frame
  - Score: 10 + the sum of the next 1 roll
- **Regular frame**: Less than 10 pins knocked down
  - Score: Sum of pins knocked down in that frame
- **10th frame special rules**: 
  - If you roll a strike or spare, you get bonus rolls to complete the scoring
  - Maximum of 3 rolls in the 10th frame

## Maximum Score

The maximum possible score is 300 points (12 strikes in a row).

## The Challenge

Create a `BowlingGame` class with methods to:
1. Record each roll (`roll(pins)`)
2. Calculate the total score (`score()`)

Start with simple test cases and gradually build up to more complex scenarios including strikes, spares, and the special 10th frame rules.

## TDD Approach

Follow the Red-Green-Refactor cycle:

1. **Red**: Write a failing test for the next small piece of functionality
2. **Green**: Write the minimal code to make the test pass
3. **Refactor**: Clean up the code while keeping all tests green
4. **Repeat**: Move on to the next test case

### Suggested Test Progression

Start simple and build complexity:
1. Gutter game (all rolls miss)
2. All ones (simple scoring)
3. One spare
4. One strike
5. Perfect game (all strikes)

## Working with the Project

This project uses Python with a virtual environment and pytest for testing.

### Setup

1. **Create and activate virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On macOS/Linux
   ```

2. **Install dependencies:**
   ```bash
   pip install pytest
   ```

3. **Deactivate virtual environment when done:**
   ```bash
   deactivate
   ```

### Running Tests

- **Run all tests:**
  ```bash
  pytest
  ```

- **Run tests with verbose output:**
  ```bash
  pytest -v
  ```

- **Run tests in watch mode (optional - install pytest-watch first):**
  ```bash
  pip install pytest-watch
  ptw
  ```

### Project Structure

```
bowling/
├── README.md
├── bowling_game.py      # Implementation
├── test_bowling_game.py # Tests
└── .venv/              # Virtual environment (git ignored)
```

---

Good luck and have fun with the kata!