from enum import Enum
from dataclasses import dataclass, field

class Light(Enum):
  RED = 1
  GREEN = 2
  YELLOW = 3

@dataclass
class TrafficLight:
  _state: Light = field(default=Light.RED)

  def next_state(self):
    next_value = self._state.value % 3 + 1
    self._state = Light(next_value)

  @property
  def state_name(self):
    return self._state.name
  
  def can_drive(self):
    return self._state == Light.GREEN

  def __str__(self):
    return f"The light is now: {self._state.name}"

light = TrafficLight()
print(light)

for i in range(10):
  print(f"{i + 1}. {light.state_name}")
  if light.state_name == 'GREEN':
    print(f"Can drive: {light.can_drive()}")
  light.next_state()
