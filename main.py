import constraint as csp
from tabulate import tabulate
import math
from sympy import ask, Q


def print_sudoku_grid(solution: dict[int, int]):
  """
    Prints a single solution dictionary as a formatted Sudoku grid.
    """
  if not solution:
    print("No solution provided.")
    return

  num_cells = len(solution)
  size = int(math.sqrt(num_cells))

  grid = []
  for row_idx in range(size):
    row = [solution[row_idx * size + col_idx] for col_idx in range(size)]
    grid.append(row)

  print(tabulate(grid, tablefmt="grid"))


def is_valid_sudoku_size(n):
  return ask(Q.composite(n))


def get_block_dimensions(n: int) -> tuple[int, int]:
  assert is_valid_sudoku_size(n)
  for i in range(int(math.sqrt(n)), 0, -1):
    if n % i == 0:
      return i, n // i
  return 0, 0


def new_board(problem: csp.Problem, size: int, initial_board: list[int] | None):
  assert is_valid_sudoku_size(size)
  if initial_board:
    assert size == int(math.sqrt(len(initial_board)))

  problem.addVariables(list(range(size * size)), list(range(1, size + 1)))

  variables = list(range(size * size))

  for i in range(0, size * size, size):
    problem.addConstraint(csp.AllDifferentConstraint(), variables[i:i + size])

  for col in range(size):
    column_vars = [variables[col + (row * size)] for row in range(size)]
    problem.addConstraint(csp.AllDifferentConstraint(), column_vars)

  block_row, block_col = get_block_dimensions(size)
  blocks: list[list[int]] = []

  for R in range(0, size, block_row):
    for C in range(0, size, block_col):
      block: list[int] = []
      for r in range(R, R + block_row):
        for c in range(C, C + block_col):
          index = (r * size) + c
          block.append(index)
      blocks.append(block)

  for block in blocks:
    problem.addConstraint(csp.AllDifferentConstraint(), block)

  if initial_board:
    for idx, v in enumerate(initial_board):

      def check(value: int, initial_value: int = v):
        return value == initial_value

      if v == 0:
        continue
      problem.addConstraint(check, [idx])


def main():
  problem = csp.Problem()
  size = 9

  initial_board = [
    5, 3, 0, 0, 7, 0, 0, 0, 0,
    6, 0, 0, 1, 9, 5, 0, 0, 0,
    0, 9, 8, 0, 0, 0, 0, 6, 0,
    8, 0, 0, 0, 6, 0, 0, 0, 3,
    4, 0, 0, 8, 0, 3, 0, 0, 1,
    7, 0, 0, 0, 2, 0, 0, 0, 6,
    0, 6, 0, 0, 0, 0, 2, 8, 0,
    0, 0, 0, 4, 1, 9, 0, 0, 5,
    0, 0, 0, 0, 8, 0, 0, 7, 9,
  ] # yapf: disable

  new_board(problem, size, initial_board)

  solutions = problem.getSolutionIter()
  for solution in solutions:
    print_sudoku_grid(solution)


if __name__ == "__main__":
  main()
