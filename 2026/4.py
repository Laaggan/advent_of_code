# Cheated this day checking this solution https://github.com/hugseverycat/aoc2026/blob/master/day04.py

data = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

with open("2026/data/4.txt") as f:
    data = f.read()

data = [x for x in data.splitlines()]

def match(barcode, length):
    candidate = ['?' for _ in range(length)]
    
    for i, c in enumerate(barcode):
        candidate_ind = i % length
        if c == '?':
            continue
        elif candidate[candidate_ind] == '?':
            candidate[candidate_ind] = c
            continue
        elif c == candidate[candidate_ind]:
            continue
        return False
    return True

def calculate_instruction_length(barcode):
    length_counter = 1
    for _ in range(1, len(barcode)):
        if match(barcode, length_counter):
            break
        length_counter += 1

    return length_counter

result = 0
full_barcode = ""
for barcode in data:
    full_barcode += barcode
    result += calculate_instruction_length(barcode)

print(result)
print(calculate_instruction_length(full_barcode))
