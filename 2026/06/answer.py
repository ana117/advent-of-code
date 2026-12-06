
"""
Write the question summary here
"""

test_data_a = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()
test_data_b = test_data_a
test_answer_a = 6
test_answer_b = 0


def get_distances(graph, start):
  queue = [start]
  distances = {start: 0}
  while queue:
    current = queue.pop(0)
    for neighbor in graph[current]:
      if neighbor not in distances:
        distances[neighbor] = distances[current] + 1
        queue.append(neighbor)
  return distances


def solve_a(data):
  answer = 0

  graph = {}
  for line in data.splitlines():
    left, right = line.split("-")
    right = right.split(",")

    left = int(left)
    right = [int(x) for x in right]

    if left not in graph:
      graph[left] = set()
    graph[left].update(right)
    for r in right:
      if r not in graph:
        graph[r] = set()
      graph[r].add(left)

  corners = [k for k, v in graph.items() if len(v) == 2]
  distances = [get_distances(graph, corner) for corner in corners]
  for node in graph.keys():
    corner_distances = set(dist[node] for dist in distances)
    if len(corner_distances) == 1:
      answer = node
      break

  return answer

def test_a():
  answer = solve_a(test_data_a)
  assert answer == test_answer_a, f"test_a failed: expected {test_answer_a} but got {answer}"


def solve_b(data):
  answer = 0
  return answer
 
def test_b():
  answer = solve_b(test_data_b)
  assert answer == test_answer_b, f"test_b failed: expected {test_answer_b} but got {answer}"


if __name__ == "__main__":
  test_a()
  test_b()
