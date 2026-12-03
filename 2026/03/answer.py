
"""
Write the question summary here
"""

test_data_a = """
#####
#####
#####
#####
#####
""".strip()
test_data_b = """
#######
#######
#######
#######
#######
#######
#######
""".strip()
test_answer_a = 30
test_answer_b = 196


def solve_a(data):
  answer = 0
  grid = [list(line) for line in data.splitlines()]

  for y in range(len(grid)):
    for x in range(len(grid[y])):
      if grid[y][x] != "#":
        continue

      for top_right_x in range(x + 1, len(grid[y])):
        if grid[y][top_right_x] == "#":
          gap = top_right_x - x - 1

          bottom_left = (x, y + gap + 1)
          bottom_right = (top_right_x, y + gap + 1)
          if bottom_left[1] < len(grid) and bottom_right[1] < len(grid):
            if grid[bottom_left[1]][bottom_left[0]] == "#" and grid[bottom_right[1]][bottom_right[0]] == "#":
              answer += 1
  
  return answer

def test_a():
  answer = solve_a(test_data_a)
  assert answer == test_answer_a, f"test_a failed: expected {test_answer_a} but got {answer}"


def solve_b(data):
  """
  x, y = 1, 0
  x2, y2 = 4, 1
  gap_x = x2 - x = 3
  gap_y = y2 - y = 1

  x3, y3 = 0, 3 = x - gap_y, y + gap_x
  x4, y4 = 3, 4 = x2 - gap_y, y2 + gap_x
  """
  answer = solve_a(data)
  grid = [list(line) for line in data.splitlines()]
  for y in range(len(grid)):
    for x in range(len(grid[y])):
      if grid[y][x] != "#":
        continue

      for top_right_x in range(x + 1, len(grid[y])):
        for top_right_y in range(y + 1, len(grid)):
          if grid[top_right_y][top_right_x] == "#":
            gap_x = top_right_x - x
            gap_y = top_right_y - y

            bottom_left = (x - gap_y, y + gap_x)
            bottom_right = (top_right_x - gap_y, top_right_y + gap_x)
            if bottom_left[0] >= 0 and bottom_right[0] >= 0 and bottom_left[1] < len(grid) and bottom_right[1] < len(grid):
              if grid[bottom_left[1]][bottom_left[0]] == "#" and grid[bottom_right[1]][bottom_right[0]] == "#":
                answer += 1

  return answer
 
def test_b():
  answer = solve_b(test_data_b)
  assert answer == test_answer_b, f"test_b failed: expected {test_answer_b} but got {answer}"


if __name__ == "__main__":
  test_a()
  test_b()
