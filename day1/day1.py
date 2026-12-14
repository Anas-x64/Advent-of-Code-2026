from collections import Counter

with open('input.txt') as f:
    lines = f.read().splitlines()

numbers = [int(line) for line in lines]

top_3 = Counter(numbers).most_common(3)

result = 1
for number, count in top_3:
    result = result * number

print(result)
