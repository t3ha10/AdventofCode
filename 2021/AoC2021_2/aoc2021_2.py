from pathlib import Path
file_path = Path(__file__).parent / 'input_2021_02.txt'

class Submarine:
    def __init__(self):
        self._depth = 0
        self._horizontal = 0

    def forward(self, number: int):
        self._horizontal += number

    def down(self, number: int):
        self._depth += number
    def up(self, number: int):
        self._depth -= number

    def load_data(self, file_name):
        with open(file_name) as f:
            for line in f:
                data = line.split()
                match data[0]:
                    case 'forward':
                        self.forward(int(data[1]))
                    case 'down':
                        self.down(int(data[1]))
                    case 'up':
                        self.up(int(data[1]))
                    case _:
                        pass

    @property                    
    def horizontal(self):
        return self._horizontal
    @property
    def depth(self):
        return self._depth
    def result(self):
        return self._horizontal * self._depth


class Submarine2(Submarine):
    def __init__(self):
        super().__init__()
        self._aim = 0
    def forward(self, number: int):
        self._horizontal += number
        self._depth += (self._aim * number)
    def down(self, number: int):
        self._aim += number
    def up(self, number: int):
        self._aim -= number





submarine1 = Submarine()
submarine1.load_data(file_path)
print(submarine1.result())
submarine2 = Submarine2()
submarine2.load_data(file_path)
print(submarine2.result())


