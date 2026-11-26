from pathlib import Path
file_path = Path(__file__).parent / 'input_2022_5.txt'

class CargoShip:
    def __init__(self):
        self.stacks = []

    def add_stack(self, stack: list) -> None:
        self.stacks.append(stack)

    def move(self, amount: int, stack_from: int, stack_to: int) -> None:
        for _ in range(amount):
            item = self.stacks[stack_from].pop()
            if not item:
                break
            self.stacks[stack_to].append(item)
    
    def top(self) -> str:
        return ''.join(stack[-1] if stack else ' ' for stack in self.stacks )

class CargoShip2(CargoShip):
    def __init__(self):
        super().__init__()

    def move(self, amount: int, stack_from: int, stack_to: int) -> None:
        items = self.stacks[stack_from][-amount:]
        self.stacks[stack_from] = self.stacks[stack_from][:-amount]
        self.stacks[stack_to].extend(items)



def init_cargo_stack(line: str, cargoship: CargoShip):
    stack = line.split()
    cargoship.add_stack(stack)

def move_cargo_stack(line: str, cargoship: CargoShip):  
    words = line.split()
    amount, stack_from, stack_to = map(int, [words[1], words[3], words[5]])
    cargoship.move(amount, stack_from, stack_to)


cargoship = CargoShip()
cargoship2 = CargoShip2()

with open(file_path) as file:
    do_action = init_cargo_stack

    for line in file:
        line = line.strip()
        if line == '':
            do_action = move_cargo_stack
            continue
        
        do_action(line, cargoship)
        do_action(line, cargoship2)
    print(cargoship.top()) # CNSZFDVLJ
    print(cargoship2.top()) #QNDWLMGNS

        


