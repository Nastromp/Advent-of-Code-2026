from collections import Counter

with open("Assets/1.0 numbers") as file:
    numbers = file.read().strip()

numbers = list(map(int, numbers.split()))

least_common = Counter(numbers).most_common()[::-1][:3]

print(least_common)

Ergebnis = least_common[0][0]* least_common[1][0]* least_common[2][0]

print(Ergebnis)