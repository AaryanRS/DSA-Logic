"""
Real-world use:
Binary Search → Fast lookup in sorted data.

Used in systems where data is already sorted, such as
searching product IDs, timestamps, database indexes, etc.

Instead of checking every item, we check the middle and
discard half of the remaining search space each time.
"""


def binary_search(numbers, target):
    left = 0
    right = len(numbers) - 1

    while left <= right:
        middle = (left + right) // 2

        if numbers[middle] == target:
            return middle

        if numbers[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1


product_ids = [102, 145, 203, 278, 310, 400, 520]

print(binary_search(product_ids, 278))  # 3
print(binary_search(product_ids, 999))  # -1