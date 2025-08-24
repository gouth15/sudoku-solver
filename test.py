from pyspark.sql import SparkSession
from pyspark.sql.dataframe import DataFrame
from sudoku import Board, Solver, Sudoku

spark: SparkSession = SparkSession.builder.appName("ReadCSVExample").getOrCreate()
data: DataFrame = spark.read.csv("./sudoku.csv", header=True)

for row in data.toLocalIterator():
    puzzle: str = row["puzzle"]
    solution: str = row["solution"]

    game = Board()
    board: Sudoku = game.generate_board(puzzle=puzzle)

    solver = Solver()
    if solver.solve(board=board):
        if game.check_board(solution=solution):
            print("SUDOKU PUZZLE SOLVED")
    else:
        print("SUDOKU PUZZLE NOT SOLVED")
