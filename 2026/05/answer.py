
"""
Write the question summary here
"""

test_data_a = """
[9] [*9] [/2] [1->9] [oct] [bksp]
""".strip()
test_data_b = test_data_a
test_answer_a = 4268
test_answer_b = 35332647


def _to_octal(display):
  if display == 0:
    return "0"
  octal = ""
  while display > 0:
    octal = str(display % 8) + octal
    display //= 8
  return octal

def _backspace(display):
  display = str(display)
  if len(display) <= 1:
    return 0
  return int(display[:-1])

def _replace(display, old_digit, new_digit):
  display = str(display)
  display = display.replace(str(old_digit), str(new_digit))
  return int(display)

def _append(display, digit):
  display = str(display)
  display += str(digit)
  return int(display)

def _multiply(display, factor):
  return display * factor

def _divide(display, divisor):
  return display // divisor

def _run_function(display, max_digit, function, *args):
  new_display = function(*args)
  if len(str(new_display)) > max_digit:
    return int(display)
  return int(new_display)


def solve_a(data):
  answer = 0

  buttons = data.split()
  buttons = [b.strip("[]") for b in buttons]

  memory = {0,}
  for _ in range(3):
    new_numbers = set()
    for button in buttons:
      for display in memory:
        if button == "bksp":
          new_numbers.add(_backspace(display))
        elif button.startswith("*"):
          factor = int(button[1:])
          new_numbers.add(_multiply(display, factor))
        elif button.startswith("/"):
          divisor = int(button[1:])
          new_numbers.add(_divide(display, divisor))
        elif button.startswith("oct"):
          new_numbers.add(int(_to_octal(display)))
        elif "->" in button:
          old_digit, new_digit = map(int, button.split("->"))
          new_numbers.add(_replace(display, old_digit, new_digit))
        else:
          digit = int(button)
          new_numbers.add(_append(display, digit))
    memory.update(new_numbers)

  answer = sum(memory)
  return answer

def test_a():
  answer = solve_a(test_data_a)
  assert answer == test_answer_a, f"test_a failed: expected {test_answer_a} but got {answer}"


def solve_b(data):
  answer = 0

  buttons = data.split()
  buttons = [b.strip("[]") for b in buttons]
  max_digit = 4

  memory = {0,}
  has_new_numbers = True
  while has_new_numbers:
    new_numbers = set()
    for button in buttons:
      for display in memory:
        if button == "bksp":
          function = _backspace
          args = (display,)
        elif button.startswith("*"):
          factor = int(button[1:])
          function = _multiply
          args = (display, factor)
        elif button.startswith("/"):
          divisor = int(button[1:])
          function = _divide
          args = (display, divisor)
        elif button.startswith("oct"):
          function = _to_octal
          args = (display,)
        elif "->" in button:
          old_digit, new_digit = map(int, button.split("->"))
          function = _replace
          args = (display, old_digit, new_digit)
        else:
          digit = int(button)
          function = _append
          args = (display, digit)
        new_numbers.add(_run_function(display, max_digit, function, *args))

    actual_new_numbers = new_numbers - memory
    memory.update(new_numbers)
    has_new_numbers = len(actual_new_numbers) > 0

  answer = sum(memory)
  return answer
 
def test_b():
  answer = solve_b(test_data_b)
  assert answer == test_answer_b, f"test_b failed: expected {test_answer_b} but got {answer}"


if __name__ == "__main__":
  test_a()
  test_b()
