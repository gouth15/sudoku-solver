import numpy as np

type Sudoku = np.ndarray
type Grid = np.ndarray

class Board:
    def __init__(self) -> None:
        pass

    def generate_board(self, puzzle: str) -> Sudoku:
        self.board: Sudoku = np.array([int(d) for d in puzzle]).reshape(9, 9)
        return self.board
    
    def check_board(self, solution: str) -> bool:
        solved_string: str = "".join(map(str, self.board.flatten()))
        return True if solved_string == solution else False
    

class Solver:
    def __init__(self) -> None:
        pass

    def get_unique_numbers(self, position: tuple[int, int]) -> set[int]:
        row, col = position
        grid_row, grid_col = row//3, col//3
        box: Grid = self.board[grid_row * 3 : grid_row * 3 + 3, grid_col * 3 : grid_col * 3 + 3]
        unique_numbers: set[int] = (set(self.board[row]) | set(self.board[:,col]) | set(box.flatten().tolist())) - {0}
        return set(range(1, 10)) - unique_numbers

    def solve(self, board: Sudoku) -> bool:
        self.board: Sudoku = board
        for row in range(self.board.shape[0]):
            for col in range(self.board.shape[1]):
                if self.board[row, col] == 0:
                    possible_set: set[int] = self.get_unique_numbers((row, col))
                    for guess in possible_set:
                        self.board[row, col] = guess
                        if self.solve(self.board): 
                            return True
                        else: 
                            self.board[row, col] = 0
                    return False
        return True
    