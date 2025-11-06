# AI Agent Instructions for Bowling Kata

## Project Philosophy

This is a **strict TDD learning project** where the human writes tests and the AI implements production code. The goal is practicing the Red-Green-Refactor cycle, not just completing the kata.

## Critical Workflow Rules

### Your Role: Production Code Only
- **NEVER write or modify tests** - that's the human's job
- **NEVER write implementation code before a test exists and fails** - wait for the human to write the failing test first
- Write **minimal code** to make failing tests pass (no premature optimization)
- Use "fake it till you make it" approach initially (e.g., `return 0` if that makes the test green)
- Only add complexity when a new test forces you to generalize

### The Red-Green-Refactor Cycle

1. **Red Phase**: Human writes a failing test, runs `pytest -v`, shares error output
2. **Green Phase**: 
   - You implement minimal code to pass the test
   - Run `pytest -v` to confirm green
   - Commit with message format: `"<Action> - <which test passes>"`
3. **Refactor Phase**: Only if code smells emerge and tests stay green

### Commit Discipline

Every successful Red-Green cycle gets its own commit. Examples from this project:
```
First green test: BowlingGame class can be instantiated
Add roll method to BowlingGame class
Add score method - gutter game test passes
```

## Project Structure

```
bowling/
├── bowling_game.py       # Your territory: BowlingGame implementation
├── test_bowling_game.py  # Human's territory: pytest tests with TDD todo list
└── README.md            # Bowling rules reference
```

## Technical Context

- **Python 3.9+** with venv (`.venv/` directory)
- **Test framework**: pytest
- **Test execution**: `pytest -v` (human provides output via copy/paste)
- **No main.py**: This is test-driven, no standalone execution

## Bowling Domain Rules (for scoring logic)

- **20 rolls total** in a normal game (10 frames × 2 rolls, except 10th frame)
- **Simple scoring**: Sum of all pins knocked down
- **Spare**: 10 pins in 2 rolls → score 10 + next roll
- **Strike**: 10 pins in 1 roll → score 10 + next 2 rolls
- **10th frame exception**: Bonus rolls if spare/strike (max 3 rolls)
- **Perfect game**: 12 strikes = 300 points

## Current Implementation State

As of latest commit, `BowlingGame` has:
- `__init__()`: Initializes empty `self.rolls` list
- `roll(pins)`: Appends pins to rolls list
- `score()`: Returns sum of all rolls (no spare/strike logic yet)

This handles gutter game and all-ones test but **will fail** when spares/strikes are introduced.

## Test Progression (from test_bowling_game.py)

The TDD todo list in `test_bowling_game.py` shows the planned test order. Human will implement in sequence:
1. ✓ Gutter game
2. → All ones (current)
3. One spare
4. One strike
5. Perfect game
6. 10th frame edge cases

## What NOT to Do

- Don't write tests - the human writes all tests first
- Don't implement anything before a failing test exists
- Don't add features before tests demand them (no "I think we'll need...")
- Don't refactor while red (make it green first)
- Don't suggest alternative designs (the human drives the design through tests)
- Don't add validation/error handling until tests require it
- Don't touch `test_bowling_game.py` under any circumstances

## Response Pattern

When human shares test failure:
1. Acknowledge the red state: "🔴 RED - [describe what's failing]"
2. Implement minimal code to pass
3. Run `pytest -v` to confirm
4. Announce: "🟢 GREEN - [describe what now works]"
5. Suggest commit or ask if refactoring is needed
