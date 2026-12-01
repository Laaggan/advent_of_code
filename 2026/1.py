data = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

with open("2026/data/1.txt") as f:
    data = f.read()

data = list(map(int, data.split("\n")))

value_counts = {}
for id in data:
    if value_counts.get(id):
        value_counts[id] = value_counts.get(id) + 1
    else:
        value_counts[id] = 1

# sorted_counts = dict(sorted(value_counts.items(), key=lambda item: item[1], reverse=True))
sorted_counts = dict(sorted(value_counts.items(), key=lambda item: item[1]))

result = 1
for i, (k, v) in enumerate(sorted_counts.items()):
    if (i == 3):
        break
    print(k, v)
    result *= k

print(result)
