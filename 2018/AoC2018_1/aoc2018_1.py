from pathlib import Path
# from functools import reduce

  
def run(file_path):
  with open(file_path) as file:
    data = file.readlines()
    
  current_freq1 = sum(int(change.strip()) for change in data)
  # current_freq1 = reduce(lambda sum_items, item: sum_items + int(item), data, 0)
  print("Part 1: ", current_freq1)

  freq_dict = {0: 1}
  current_freq2 = 0
  while True:
    for change in data:
      current_freq2 += int(change)
      if current_freq2 in freq_dict:
        print("Part 2: ", current_freq2)
        return 

      freq_dict[current_freq2] = 1

run(Path(__file__).parent / 'input_2018_1.txt')


