# Minesweeper Game

A console-based implementation of the classic Minesweeper game in Python with comprehensive unit tests and input validation.

## Features

- ✅ Configurable grid size (n × n)
- ✅ Configurable number of mines
- ✅ Random mine placement
- ✅ Adjacent mine counting
- ✅ Recursive cell revealing for empty cells
- ✅ Input validation and error handling
- ✅ Win/lose detection
- ✅ Comprehensive unit tests
- ✅ Clean console-based UI

## Requirements

- Python 3.7 or higher
- No external dependencies required (uses only standard library)

## Installation

1. **Download the files:**
   - `minesweeper.py` - Main game implementation
   - `test_minesweeper.py` - Unit tests

2. **Ensure both files are in the same directory**

## How to Run

### Running the Game

Open a terminal/command prompt and navigate to the directory containing the files, then run:

```bash
python minesweeper.py
```

### Game Instructions

1. **Enter grid size:** Input an integer n to create an n × n grid (e.g., 5 for a 5×5 grid)

2. **Enter number of mines:** Input the number of mines (must be less than n²)

3. **Play the game:**
   - Enter coordinates in format: `row, column` (e.g., `0, 0`)
   - Both row and column are zero-indexed (0 to n-1)
   - Type `quit` to exit the game

4. **Grid symbols:**
   - `#` = Unrevealed cell
   - `*` = Mine (shown only when game ends)
   - `0-8` = Number of adjacent mines
   - ` ` (space) = Revealed cell with no adjacent mines

5. **Win condition:** Reveal all cells that don't contain mines

6. **Lose condition:** Reveal a cell containing a mine

### Example Gameplay

```
WELCOME TO MINESWEEPER

Enter grid size (n for n x n grid): 5
Enter number of mines (less than 25): 5

Game started!
Enter coordinates as: row, column (e.g., 0, 0)
Legend: # = unrevealed, * = mine, numbers = adjacent mines

    0  1  2  3  4
   ---------------
 0|  #  #  #  #  #
 1|  #  #  #  #  #
 2|  #  #  #  #  #
 3|  #  #  #  #  #
 4|  #  #  #  #  #

Enter coordinates (or 'quit' to exit): 2, 2
```

## Running Unit Tests

To run all unit tests:

```bash
python test_minesweeper.py
```

To run tests with verbose output:

```bash
python test_minesweeper.py -v
```

To run specific test classes:

```bash
python -m unittest test_minesweeper.TestMinesweeperInitialization
python -m unittest test_minesweeper.TestInputValidation
python -m unittest test_minesweeper.TestGamePlay
python -m unittest test_minesweeper.TestGameOverConditions
```

### Test Coverage

The test suite includes:

1. **Grid Initialization Tests:**
   - Valid parameter initialization
   - Correct number of mines placement
   - Invalid grid size handling
   - Invalid mine count handling
   - Grid dimension verification
   - Adjacent mine counting accuracy

2. **Input Validation Tests:**
   - Valid input formats
   - Out-of-bounds coordinates
   - Invalid input formats
   - Non-integer inputs

3. **Gameplay Tests:**
   - Revealing safe cells
   - Revealing mines
   - Preventing duplicate reveals
   - Win condition detection
   - Game over state enforcement

4. **Game Over Conditions Tests:**
   - Mine hit scenarios
   - All safe cells revealed
   - Partial completion states

5. **Edge Cases Tests:**
   - Zero mines scenario
   - Maximum mines scenario
   - Single cell grid
   - Revealed cell counting

## Project Structure

```
minesweeper/
│
├── minesweeper.py          # Main game implementation
├── test_minesweeper.py     # Unit tests
└── README.md               # This file
```

## Code Architecture

### Main Classes

**`Minesweeper` Class:**
- `__init__(size, num_mines)` - Initialize game with parameters
- `display_grid(reveal_all)` - Display current game state
- `validate_input(user_input, size)` - Validate and parse user input
- `reveal_cell(row, col)` - Reveal a cell and handle game logic
- `_initialize_grid()` - Set up mines and calculate adjacent counts
- `_count_adjacent_mines(row, col)` - Count mines around a cell
- `_reveal_adjacent(row, col)` - Recursively reveal empty cells
- `_check_win()` - Check if player has won
- `get_revealed_count()` - Get number of revealed cells

### Validation Rules

1. **Grid Size:**
   - Must be a positive integer
   - Creates an n × n grid

2. **Mine Count:**
   - Must be non-negative
   - Must be less than n² (total cells)

3. **Coordinates:**
   - Must be in format: `row, column`
   - Both must be integers
   - Both must be in range [0, n-1]
   - Cannot select already revealed cells

## Error Handling

The game handles various errors gracefully:

- Invalid grid size or mine count during initialization
- Malformed coordinate input
- Out-of-bounds coordinates
- Attempting to reveal already revealed cells
- Non-integer inputs

## Example Test Run

```bash
$ python test_minesweeper.py -v
test_adjacent_mine_counting (__main__.TestMinesweeperInitialization) ... ok
test_correct_number_of_mines (__main__.TestMinesweeperInitialization) ... ok
test_grid_dimensions (__main__.TestMinesweeperInitialization) ... ok
test_invalid_grid_size (__main__.TestMinesweeperInitialization) ... ok
test_invalid_mine_count (__main__.TestMinesweeperInitialization) ... ok
test_valid_initialization (__main__.TestMinesweeperInitialization) ... ok
...

----------------------------------------------------------------------
Ran 23 tests in 0.015s

OK
```

## Future Enhancements

Potential improvements for future versions:

- Flag marking system
- Timer functionality
- Difficulty presets (Easy, Medium, Hard)
- Save/load game state
- Colorized console output
- GUI version
- High score tracking

## Troubleshooting

**Issue:** `ModuleNotFoundError: No module named 'minesweeper'`
- **Solution:** Ensure `minesweeper.py` and `test_minesweeper.py` are in the same directory

**Issue:** Game doesn't start
- **Solution:** Verify you're using Python 3.7 or higher with `python --version`

**Issue:** Tests fail
- **Solution:** Ensure both files are unmodified and in the same directory

## License

This project is provided as-is for educational purposes.

## Author

Created as a programming exercise to demonstrate:
- Object-oriented programming in Python
- Test-driven development
- Input validation
- Game logic implementation
- Console-based UI design

---

**Enjoy playing Minesweeper!** 💣🎮
