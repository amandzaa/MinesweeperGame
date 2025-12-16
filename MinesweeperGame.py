import random
from typing import List, Tuple, Set


class Minesweeper:
    """Console-based Minesweeper game implementation."""
    
    def __init__(self, size: int, num_mines: int):
        """
        Initialize the Minesweeper game.
        
        Args:
            size: Grid size (n x n)
            num_mines: Number of mines to place
            
        Raises:
            ValueError: If parameters are invalid
        """
        self._validate_params(size, num_mines)
        self.size = size
        self.num_mines = num_mines
        self.grid = [[0 for _ in range(size)] for _ in range(size)]
        self.revealed = [[False for _ in range(size)] for _ in range(size)]
        self.mine_positions: Set[Tuple[int, int]] = set()
        self.game_over = False
        self.won = False
        self._initialize_grid()
    
    @staticmethod
    def _validate_params(size: int, num_mines: int) -> None:
        """Validate grid size and number of mines."""
        if not isinstance(size, int) or size <= 0:
            raise ValueError("Grid size must be a positive integer")
        if not isinstance(num_mines, int) or num_mines < 0:
            raise ValueError("Number of mines must be non-negative")
        if num_mines >= size * size:
            raise ValueError(f"Number of mines must be less than {size * size}")
    
    def _initialize_grid(self) -> None:
        """Place mines randomly and calculate adjacent mine counts."""
        # Place mines randomly
        positions = [(i, j) for i in range(self.size) for j in range(self.size)]
        self.mine_positions = set(random.sample(positions, self.num_mines))
        
        # Mark mines in grid
        for row, col in self.mine_positions:
            self.grid[row][col] = -1  # -1 represents a mine
        
        # Calculate adjacent mine counts
        for row in range(self.size):
            for col in range(self.size):
                if self.grid[row][col] != -1:
                    self.grid[row][col] = self._count_adjacent_mines(row, col)
    
    def _count_adjacent_mines(self, row: int, col: int) -> int:
        """Count mines in adjacent cells."""
        count = 0
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                r, c = row + dr, col + dc
                if 0 <= r < self.size and 0 <= c < self.size:
                    if self.grid[r][c] == -1:
                        count += 1
        return count
    
    def display_grid(self, reveal_all: bool = False) -> None:
        """
        Display the current game grid.
        
        Args:
            reveal_all: If True, show all cells (for game over)
        """
        print("\n   ", end="")
        for col in range(self.size):
            print(f"{col:2}", end=" ")
        print("\n   " + "-" * (self.size * 3))
        
        for row in range(self.size):
            print(f"{row:2}|", end=" ")
            for col in range(self.size):
                if reveal_all or self.revealed[row][col]:
                    if self.grid[row][col] == -1:
                        print(" *", end=" ")
                    elif self.grid[row][col] == 0:
                        print("  ", end=" ")
                    else:
                        print(f"{self.grid[row][col]:2}", end=" ")
                else:
                    print(" #", end=" ")
            print()
        print()
    
    @staticmethod
    def validate_input(user_input: str, size: int) -> Tuple[int, int]:
        """
        Validate and parse user input.
        
        Args:
            user_input: User input string in format "row, col"
            size: Grid size for boundary validation
            
        Returns:
            Tuple of (row, col)
            
        Raises:
            ValueError: If input is invalid
        """
        try:
            parts = user_input.strip().split(',')
            if len(parts) != 2:
                raise ValueError("Input must be in format: row, column")
            
            row = int(parts[0].strip())
            col = int(parts[1].strip())
            
            if not (0 <= row < size and 0 <= col < size):
                raise ValueError(f"Coordinates must be between 0 and {size - 1}")
            
            return row, col
        except (ValueError, IndexError) as e:
            if "invalid literal" in str(e):
                raise ValueError("Coordinates must be valid integers")
            raise
    
    def reveal_cell(self, row: int, col: int) -> bool:
        """
        Reveal a cell and handle game logic.
        
        Args:
            row: Row coordinate
            col: Column coordinate
            
        Returns:
            True if move was valid, False otherwise
            
        Raises:
            ValueError: If cell already revealed
        """
        if self.game_over:
            return False
        
        if self.revealed[row][col]:
            raise ValueError("Cell already revealed")
        
        self.revealed[row][col] = True
        
        # Check if mine
        if self.grid[row][col] == -1:
            self.game_over = True
            return True
        
        # If cell has no adjacent mines, reveal adjacent cells
        if self.grid[row][col] == 0:
            self._reveal_adjacent(row, col)
        
        # Check win condition
        if self._check_win():
            self.game_over = True
            self.won = True
        
        return True
    
    def _reveal_adjacent(self, row: int, col: int) -> None:
        """Recursively reveal adjacent cells with no mines."""
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                r, c = row + dr, col + dc
                if 0 <= r < self.size and 0 <= c < self.size:
                    if not self.revealed[r][c] and self.grid[r][c] != -1:
                        self.revealed[r][c] = True
                        if self.grid[r][c] == 0:
                            self._reveal_adjacent(r, c)
    
    def _check_win(self) -> bool:
        """Check if all non-mine cells are revealed."""
        for row in range(self.size):
            for col in range(self.size):
                if self.grid[row][col] != -1 and not self.revealed[row][col]:
                    return False
        return True
    
    def get_revealed_count(self) -> int:
        """Get count of revealed cells."""
        return sum(sum(row) for row in self.revealed)


def play_game():
    """Main game loop."""
    print("=" * 50)
    print("WELCOME TO MINESWEEPER")
    print("=" * 50)
    
    # Get game parameters
    while True:
        try:
            size = int(input("\nEnter grid size (n for n x n grid): "))
            num_mines = int(input(f"Enter number of mines (less than {size * size}): "))
            game = Minesweeper(size, num_mines)
            break
        except ValueError as e:
            print(f"Error: {e}")
            print("Please try again.\n")
    
    print("\nGame started!")
    print("Enter coordinates as: row, column (e.g., 0, 0)")
    print("Legend: # = unrevealed, * = mine, numbers = adjacent mines\n")
    
    # Game loop
    while not game.game_over:
        game.display_grid()
        
        try:
            user_input = input("Enter coordinates (or 'quit' to exit): ")
            
            if user_input.lower() == 'quit':
                print("\nThanks for playing!")
                return
            
            row, col = game.validate_input(user_input, game.size)
            game.reveal_cell(row, col)
            
        except ValueError as e:
            print(f"Error: {e}")
            continue
    
    # Game over
    game.display_grid(reveal_all=True)
    
    if game.won:
        print("🎉 CONGRATULATIONS! You won! 🎉")
    else:
        print("💥 BOOM! You hit a mine! Game Over!")
    
    print(f"\nCells revealed: {game.get_revealed_count()}/{game.size * game.size}")


if __name__ == "__main__":
    play_game()
