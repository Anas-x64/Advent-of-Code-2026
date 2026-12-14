from collections import Counter

with open('input.txt') as f:
    lines = f.read().splitlines()

numbers = [int(line) for line in lines]

list = Counter(numbers).most_common()
least_3 = list[-3:]

result = 1
for number, count in least_3:
    result = result * number

print(result)
    
