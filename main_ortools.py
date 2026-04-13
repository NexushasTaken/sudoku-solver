from ortools.sat.python import cp_model
from ortools.sat.python.cp_model_helper import IntVar
from sympy import ask, Q
import math


class AllSolutionCollector(cp_model.CpSolverSolutionCallback):

  def __init__(self, cells: list[IntVar], size: int):
    super().__init__()
    self.cells = cells
    self.size = size

  def on_solution_callback(self):
    size = self.size
    for i in range(0, size * size, size):
      print([self.value(cell) for cell in self.cells[i:i + size]])
    print()


def is_valid_sudoku_size(n):
  return ask(Q.composite(n))


def get_block_dimensions(n: int) -> tuple[int, int]:
  assert is_valid_sudoku_size(n)
  for i in range(int(math.sqrt(n)), 0, -1):
    if n % i == 0:
      return i, n // i
  return 0, 0


def main():
  model = cp_model.CpModel()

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
  assert size * size == len(initial_board)

  cells = []
  for r in range(size):
    for c in range(size):
      var = model.new_int_var(1, 9, f"cell[{r}, {c}]")
      cells.append(var)

  for i in range(0, size * size, size):
    model.add_all_different(cells[i:i + size])

  for col in range(size):
    column_vars = [cells[col + (row * size)] for row in range(size)]
    model.add_all_different(column_vars)

  block_row, block_col = get_block_dimensions(size)
  blocks: list[list[int]] = []

  for R in range(0, size, block_row):
    for C in range(0, size, block_col):
      block: list[int] = []
      for r in range(R, R + block_row):
        for c in range(C, C + block_col):
          index = (r * size) + c
          block.append(cells[index])
      blocks.append(block)

  for block in blocks:
    model.add_all_different(block)

  if initial_board:
    for idx, cell in enumerate(initial_board):
      if cell == 0:
        continue

      model.add(cells[idx] == cell)

  solver = cp_model.CpSolver()

  solution_printer = AllSolutionCollector(cells, size)
  status = solver.SearchForAllSolutions(model, solution_printer)


if __name__ == '__main__':
  main()
