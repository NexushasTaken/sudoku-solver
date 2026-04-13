import constraint as csp
from tabulate import tabulate
import math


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


def get_largest_factor(n: int):
  if n < 2:
    return n
  for i in range(2, int(math.sqrt(n)) + 1):
    if n % i == 0:
      return n // i
  return 1


problem = csp.Problem()


def new_board(problem: csp.Problem, size: int, initial_board: list[int] | None):
  problem.addVariables(list(range(size * size)), list(range(1, size + 1)))

  variables = list(range(size * size))

  for i in range(0, size * size, size):
    problem.addConstraint(csp.AllDifferentConstraint(), variables[i:i + size])

  for col in range(size):
    column_vars = [variables[col + (row * size)] for row in range(size)]
    problem.addConstraint(csp.AllDifferentConstraint(), column_vars)

  if not initial_board:
    return

  assert size == int(math.sqrt(len(initial_board)))

  for idx, v in enumerate(initial_board):

    def check(value: int, initial_value: int = v):
      return value == initial_value

    if v == 0:
      continue
    problem.addConstraint(check, [idx])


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

new_board(problem, 9, None)

solutions = problem.getSolutionIter()
for solution in solutions:
  print_sudoku_grid(solution)
  break
