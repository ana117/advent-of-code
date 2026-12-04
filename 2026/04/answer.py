
"""
Write the question summary here
"""

test_data_a = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
""".strip()
test_data_b = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
""".strip()
test_answer_a = 16
test_answer_b = 16


def solve_a(data):
  answer = 0
  for colors in data.splitlines():
    pattern_length = 1

    while pattern_length <= len(colors):
      chunks = [colors[i:i + pattern_length] for i in range(0, len(colors), pattern_length)]
      is_valid_pattern = True

      for i in range(pattern_length):
        target_character = None
        for chunk in chunks:
          if i < len(chunk) and chunk[i] != '?':
            if target_character is None:
              target_character = chunk[i]
            elif target_character != chunk[i]:
              is_valid_pattern = False
              break

      if is_valid_pattern:
        answer += pattern_length
        break
      pattern_length += 1

  return answer

def test_a():
  answer = solve_a(test_data_a)
  assert answer == test_answer_a, f"test_a failed: expected {test_answer_a} but got {answer}"


def solve_b(data):
  answer = 0
  colors = data.splitlines()
  colors = ''.join(colors)

  pattern_length = 1
  while pattern_length <= len(colors):
    chunks = [colors[i:i + pattern_length] for i in range(0, len(colors), pattern_length)]
    is_valid_pattern = True

    for i in range(pattern_length):
      target_character = None
      for chunk in chunks:
        if i < len(chunk) and chunk[i] != '?':
          if target_character is None:
            target_character = chunk[i]
          elif target_character != chunk[i]:
            is_valid_pattern = False
            break

    if is_valid_pattern:
      answer += pattern_length
      break
    pattern_length += 1

  return answer
 
def test_b():
  answer = solve_b(test_data_b)
  assert answer == test_answer_b, f"test_b failed: expected {test_answer_b} but got {answer}"


if __name__ == "__main__":
  test_a()
  test_b()
