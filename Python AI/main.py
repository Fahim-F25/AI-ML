def compute_ratio(x, y):
  try:
    return (x + y) / (x * y)
  except ZeroDivisionError:
    return "Can't divide by zero."

cr = compute_ratio(10, 20)
print(cr)