
"""
Write the question summary here
"""

test_data_a = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""".strip()
test_data_b = test_data_a
test_answer_a = 186276
test_answer_b = 193050


def solve_a(data):
  answer = 1
  lines = data.split('\n')
  memory = {}
  for number in lines:
    if number not in memory:
      memory[number] = 0
    memory[number] += 1
  top_3 = sorted(memory.items(), key=lambda x: x[1], reverse=True)[:3]
  for number in top_3:
    answer *= int(number[0])
  return answer

def test_a():
  answer = solve_a(test_data_a)
  assert answer == test_answer_a, f"test_a failed: expected {test_answer_a} but got {answer}"


def solve_b(data):
  answer = 1
  lines = data.split('\n')
  memory = {}
  for number in lines:
    if number not in memory:
      memory[number] = 0
    memory[number] += 1
  top_3 = sorted(memory.items(), key=lambda x: x[1])[:3]
  for number in top_3:
    answer *= int(number[0])
  return answer
 
def test_b():
  answer = solve_b(test_data_b)
  assert answer == test_answer_b, f"test_b failed: expected {test_answer_b} but got {answer}"


if __name__ == "__main__":
  test_a()
  test_b()
