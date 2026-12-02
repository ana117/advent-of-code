
"""
Write the question summary here

roygbv
012345
"""

test_data_a = """
roygbv
""".strip()
test_data_b = """
roygbvroygbvroygbv
""".strip()
test_answer_a = 11
test_answer_b = 103

PATTERN = "roygbv"
PATTERN_VALUES = {c: i for i, c in enumerate(PATTERN)}

def solve_a(data):
  answer = 0
  current = "r"
  for target in data:
    gap = PATTERN_VALUES[target] - PATTERN_VALUES[current]
    if gap > 0:
      answer += gap
    else:
      answer += gap + len(PATTERN)
    current = target
  return answer

def test_a():
  answer = solve_a(test_data_a)
  assert answer == test_answer_a, f"test_a failed: expected {test_answer_a} but got {answer}"


def solve_b(data):
  answer = 0
  counter = {}
  for letter in data:
    counter[letter] = counter.get(letter, 0) + 1
  used = {"r"}
  current = "r"
  answer +=counter.get(current, 0) * len(PATTERN)
  while len(used) < len(PATTERN):
    for gap in range(5, -1, -1):
      next_letter = PATTERN[(PATTERN_VALUES[current] + gap) % len(PATTERN)]
      if next_letter not in used:
        break
    if counter.get(next_letter):
      answer += gap
      answer += (counter.get(next_letter, 0) - 1) * len(PATTERN)
      current = next_letter
    used.add(next_letter)
  return answer
 
def test_b():
  answer = solve_b(test_data_b)
  assert answer == test_answer_b, f"test_b failed: expected {test_answer_b} but got {answer}"


if __name__ == "__main__":
  test_a()
  test_b()
