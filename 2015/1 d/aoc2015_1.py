from pathlib import Path
file_path = Path(__file__).parent / "input_2015_1.txt"
with open(file_path) as file:
    INSTRUCTIONS = file.read() 

class Santa:
    basement_is_visited = False

    def __init__(self):
        self._floor = 0
        self._position = 0

    def move(self, character):
        if character == '(':
            self._floor += 1
        else:
            self._floor -= 1
    
    def is_basement(self, index):
        if self._floor == -1 and not Santa.basement_is_visited:
            self._position = index + 1
            Santa.basement_is_visited = True

    @property
    def floor(self):
        return self._floor
        
    @property
    def position(self):
        return self._position


santa = Santa()
for index, character in enumerate(INSTRUCTIONS):
    santa.move(character)
    santa.is_basement(index)

print('Part 1:', santa.floor)
print('Part 2:',santa.position)

