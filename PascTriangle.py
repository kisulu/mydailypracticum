##--- PascTriangle.py -------------------------------
##--- Author: Benedikt M.----------------------------
##--- Date: 2023-10-05 ------------------------------
"""Build and print Pascal's Triangle with a specified number of rows."""

row_0 = [0]

def build_pascals_triangle(n):
  """Return a list of rows for Pascal's Triangle with n rows.
  Each row is a list of integers.
  """
  if n <= 0:
    return []

  ##--- Nested List (List within a List) or 2D List ---##
  rows = [[1]]

  for _ in range(1, n):
    ##--- Previous row is accessed by -1 indexing as the last element of rows---##
    """
    if n = 5, then prev row is 4th row accessed by rows[-1] indexing as the last element of rows from 0 to n-1.
    """
    prev = rows[-1]

    ##--- Next row Initialized with 1 element with is 1 ---##
    next_row = [1]
    
    ##--- Generate the intermediate values of the next row ---##
    """
    accessing the last element of previous row using len(prev) - 1
    and adding the adjacent elements to form the next row.
    """
    for i in range(len(prev) - 1):
      next_element = prev[i] + prev[i + 1]
      next_row.append(next_element)
    next_row.append(1)

    ##--- Append the generated next_row to rows ---##
    rows.append(next_row)
  ## print(rows[-1])
  return rows


def format_and_print_triangle(rows):
  """Print rows as comma-separated values and center each row according to the width
  of the last (widest) row using string formatting.
  """
  if not rows:
    print("(no rows) or (negative input) or (zero value)")
    return

  # Prepare string versions of rows
  str_rows = [", ".join(map(str, r)) for r in rows]

  # Width of the last row determines centering
  width = len(str_rows[-1])

  for s in str_rows:
    print(s.center(width))


if __name__ == "__main__":
  try:
    n = int(input("How many rows do you want? ").strip())
  except ValueError:
    print("Please enter a valid integer.")
  else:
    rows = build_pascals_triangle(n)
    format_and_print_triangle(rows)
