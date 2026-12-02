col_seq="roygbv"
program="obbvb"
program="rybryb"
program="roygbvroygbvroygbv"

# We always start at red
max_dist = {
    "r": 6,
    "v": 5,
    "b": 4,
    "g": 3,
    "y": 2,
    "o": 1
}

with open("2026/data/2.txt") as f:
    program = f.read()

counts = {}

for c in program:
    counts[c] = counts.get(c, 0) + 1

program = ""
for k, v in max_dist.items():
    if counts.get(k):
        program += counts.get(k)*k

print(program)
distances = {}
for i, c1 in enumerate(col_seq):
    tmp_distances = {}
    for dist, j in enumerate(range(i + 1, i + 7)):
        tmp_distances[col_seq[j % 6]] = dist + 1
        
    distances[c1] = tmp_distances
# print(distances)

result = 0
prev = "r"
for curr in program:
    result += distances[prev][curr]
    prev = curr

print(result)
