
import itertools

numbers = [1, 2, 3]

permutations = itertools.permutations(numbers)

print("Cac hoan vi cua danh sach [1, 2, 3]:")

for item in permutations:
    print(item)
