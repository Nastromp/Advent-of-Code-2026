from collections import Counter

with open("Assets/1.0 numbers") as file:
    numbers = file.read().strip()

numbers = list(map(int, numbers.split()))

most_common = Counter(numbers).most_common(3)

print(most_common)

Ergebnis = most_common[0][0]* most_common[1][0]* most_common[2][0]

print(Ergebnis)