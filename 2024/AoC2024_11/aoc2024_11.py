from pathlib import Path
from functools import cache
from dataclasses import dataclass


with open(Path(__file__).parent / 'input_2024_11.txt') as f:
    data = f.read().split(' ')
stones_values = [int(item) for item in data]
@dataclass
class Stone:
    value: int

    # def __init__(self, stone_value: int) -> None:
    #     self.value = stone_value

    # def __repr__(self) -> str:
    #     return f'<Stone({self.value})>'

    def left_half(self) -> int:
        half_point = len(str(self.value)) // 2
        return int(str(self.value)[:half_point])
    
    def right_half(self) -> int:
        half_point = len(str(self.value)) // 2
        return int(str(self.value)[half_point:])
    
    def blink(self) -> tuple['Stone'] | tuple['Stone', 'Stone']:
        if self.value == 0:
            return (Stone(1), )
        elif len(str(self.value)) % 2 == 0:
            return (Stone(self.left_half()), Stone(self.right_half()))
        else:
            return (Stone(self.value * 2024), )
    # def __eq__(self, other: object) -> bool:
    #     if isinstance(other, Stone):
    #         return self.value == other.value
    #     return NotImplemented

    def __hash__(self) -> int:
        return hash(self.value)

@cache
def count_stones(stone: Stone, blinks: int) -> int:
    if blinks == 0:
        return 1
    return sum(count_stones(stone_result, blinks - 1) for stone_result in stone.blink())


# Part 1
print(sum(count_stones(Stone(stone_value), 25) for stone_value in stones_values))

# Part 2
print(sum(count_stones(Stone(stone_value), 75) for stone_value in stones_values))
                
