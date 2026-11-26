"""
Real-world use:
BFS → Finding the shortest connection in a social network.

BFS explores people level by level, so in an unweighted
network the first time we reach someone is through the
minimum number of connections.
"""

from collections import deque


social_network = {
    "Aaryan": ["Rahul", "Aman"],
    "Rahul": ["Aaryan", "Priya"],
    "Aman": ["Aaryan"],
    "Priya": ["Rahul", "Neha"],
    "Neha": ["Priya"],
}


def shortest_connection(start, target):
    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        person, distance = queue.popleft()

        if person == target:
            return distance

        for friend in social_network[person]:
            if friend not in visited:
                visited.add(friend)
                queue.append((friend, distance + 1))

    return -1


print(shortest_connection("Aaryan", "Neha"))
print(shortest_connection("Aaryan", "Priya"))