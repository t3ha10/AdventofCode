from pathlib import Path
file_path = Path(__file__).parent / 'input_2015_3.txt'

class Santa:
  MOVEMENT = {'^': 1j, 'v': -1j, '>': 1, '<': -1}
  


def coordinate(character, a, b):
  if character == "^":
    b += 1
  elif character == "v":
    b -= 1
  elif character == ">":
    a += 1
  elif character == "<":
    a -= 1
  return (a, b)

def init_location(location, positions):
  if not location in positions: 
    positions[location] = 1
  else:
    positions[location] += 1
  return positions

with open(file_path) as file:
  INTRUCTIONS = file.read().strip()
# part 1
positions = {(0, 0): 1}
x = 0
y = 0
for character in INTRUCTIONS:
  x, y = coordinate(character, x, y)
  location = x, y
  init_location(location, positions)
print(f"{len(positions)} houses")

# part 2
new_positions = {(0, 0): 1}
x_santa = 0
y_santa = 0
x_robo = 0
y_robo = 0

i = 0
for character in INTRUCTIONS:
  i += 1
  if i % 2 != 0:
    x_santa, y_santa = coordinate(character, x_santa, y_santa)
    location = x_santa, y_santa
    init_location(location, new_positions)
  else:
    x_robo, y_robo = coordinate(character, x_robo, y_robo)
    location = x_robo, y_robo
    init_location(location, new_positions)
print(f"{len(new_positions)} houses")




