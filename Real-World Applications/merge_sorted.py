"""
Real-world use:
Two Pointers → Merging already-sorted data.

Used when combining sorted feeds, logs, database results,
or files without sorting the entire combined result again.
"""


def merge_sorted(a, b):
    i = 0
    j = 0
    result = []

    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1

    # Add remaining items
    result.extend(a[i:])
    result.extend(b[j:])

    return result


feed_a = [10, 20, 30, 50]
feed_b = [15, 25, 40, 60]

print(merge_sorted(feed_a, feed_b))