# Python Sudoku Solver

[![Python](https://img.shields.io/badge/Python-3.13%2B-blue?logo=python&logoColor=yellow)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/Numpy-2.3%2B-blue?logo=numpy&logoColor=white)](https://numpy.org/)
[![PySpark](https://img.shields.io/badge/Apache-Spark-FDEE21?logo=apache-spark&logoColor=black)](https://spark.apache.org/)
[![Dataset](https://img.shields.io/badge/Dataset-Kaggle-blue.svg)](https://www.kaggle.com/datasets/rohanrao/sudoku)

A simple and efficient Sudoku solver implemented in Python using a backtracking algorithm. The project uses NumPy for board manipulation and includes a test script that leverages PySpark to read and process a large dataset of Sudoku puzzles from a CSV file.

## Features

-   Solves any standard 9x9 Sudoku puzzle.
-   Efficient backtracking algorithm for finding solutions.
-   Object-oriented design with `Board` and `Solver` classes.
-   Utilizes NumPy for efficient grid operations.
-   Includes a test script to solve and verify puzzles from the [Kaggle Sudoku dataset](https://www.kaggle.com/datasets/rohanrao/sudoku).

## Directory Structure

```
.
└── sudoku-solver/
    ├── sudoku.py       # Contains the Board and Solver classes
    ├── test.py         # Test script to solve puzzles from a CSV
    └── sudoku.csv      # Dataset with puzzles and solutions (needs to be downloaded)
```

## Getting Started

Follow these instructions to get the project set up and running on your local machine.

### Prerequisites

-   Python 3.8 or higher
-   pip (Python package installer)
-   Java 8 or later (required for PySpark)

### Installation

1.  **Clone the repository:**
    ```sh
    git clone <your-repository-url>
    cd <your-repository-name>
    ```

2.  **Create a virtual environment (recommended):**
    ```sh
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required packages:**
    ```sh
    pip install numpy pyspark
    ```

### Download the Dataset

The test script `test.py` relies on the `sudoku.csv` file from a Kaggle dataset.

1.  **Download the dataset using the following command:**
    *Note: You may need to have your Kaggle API token (`kaggle.json`) set up.*
    ```bash
    #!/bin/bash
    curl -L -o ./sudoku.zip\
      https://www.kaggle.com/api/v1/datasets/download/rohanrao/sudoku
    ```

2.  **Unzip the file and place it in the correct directory:**
    ```sh
    unzip sudoku.zip
    mv sudoku.csv sudoku-solver/
    rm sudoku.zip
    ```
    Ensure the final `sudoku.csv` file is located inside the `sudoku-solver` directory.

## Usage

To run the solver against the dataset, navigate to the project directory and execute the test script.

```sh
cd sudoku-solver
python test.py
```

The script will iterate through each puzzle in `sudoku.csv`, solve it, and verify the solution. You should see the following output for each correctly solved puzzle:

```
SUDOKU PUZZLE SOLVED
SUDOKU PUZZLE SOLVED
...
```

If a puzzle cannot be solved or the solution is incorrect, it will print `SUDOKU PUZZLE NOT SOLVED`.

## Code Overview

### `sudoku.py`

-   **`Board` Class**: Handles the state of the Sudoku board.
    -   `generate_board(puzzle: str)`: Converts a puzzle string into a 9x9 NumPy array.
    -   `check_board(solution: str)`: Compares the solved board against a solution string to verify correctness.
-   **`Solver` Class**: Contains the logic for solving the puzzle.
    -   `solve(board: Sudoku)`: The main recursive function that implements the backtracking algorithm.
    -   `get_unique_numbers(position: tuple)`: Finds all valid numbers that can be placed in a given empty cell.

### `test.py`

-   This script serves as the entry point for testing the solver.
-   It initializes a **PySpark Session** to read the `sudoku.csv` file into a DataFrame.
-   It iterates through each row (puzzle/solution pair) of the DataFrame.
-   For each puzzle, it instantiates the `Board` and `Solver`, runs the solver, and verifies the result.

## Algorithm: Backtracking

The solver uses a classic backtracking algorithm to find a solution:

1.  **Scan the Board**: Find the next empty cell (represented by `0`). If no empty cells are found, the puzzle is solved.
2.  **Try Possible Numbers**: For the current empty cell, iterate through all valid numbers (1-9) that do not violate Sudoku rules (i.e., the number is not already present in the current row, column, or 3x3 grid).
3.  **Recurse**: Place a valid number in the cell and recursively call the `solve` function to continue solving the rest of the board.
4.  **Backtrack**:
    -   If the recursive call returns `True`, it means a solution was found, and we can return `True` up the call stack.
    -   If the recursive call returns `False`, it means the current number did not lead to a solution. In this case, we **backtrack** by resetting the cell to `0` and trying the next valid number.
5.  **No Solution**: If all numbers (1-9) have been tried for a cell and none lead to a solution, return `False`.