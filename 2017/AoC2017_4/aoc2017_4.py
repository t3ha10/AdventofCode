from pathlib import Path
file_path = Path(__file__).parent / 'input_2017_4.txt'

def is_valid1(list_strings):
  return len(set(list_strings)) == len(list_strings)

def is_valid2(list_strings):
  arrange_list = []
  for string in list_strings:
    arrange_list.append("".join(sorted(string)))

  return len(set(arrange_list)) == len(arrange_list)

with open(file_path) as file:
  valid_pw_count1 = 0
  valid_pw_count2 = 0

  for line in file:
    parts = line.strip().split(" ")
    if is_valid1(parts):
      valid_pw_count1 += 1
      if is_valid2(parts):
        valid_pw_count2 += 1
  
  print('Part 1: ', valid_pw_count1)
  print('Part 2: ', valid_pw_count2)









# def is_alphabet(text):
#   for letter in text:
#     if not letter.isalpha() and letter.isspace():
#       return False
#   return True