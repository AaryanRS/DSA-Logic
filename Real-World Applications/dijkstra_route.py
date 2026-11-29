"""
Real-world use:
Dijkstra's Algorithm → GPS and route-planning systems.

Roads have different distances/costs. Dijkstra keeps exploring
the currently cheapest known route so we can find the shortest
path between locations.
"""

import heapq


graph = {
    "Pune": [("Mumbai", 5), ("Nashik", 1)],
    "Nashik": [("Mumbai", 3)],
    "Mumbai": [],
}


def shortest_distance(graph, start, target):
    distances = {city: float("inf") for city in graph}
    distances[start] = 0

    # (distance, city)
    heap = [(0, start)]

    while heap:
        current_distance, city = heapq.heappop(heap)

        if city == target:
            return current_distance

        if current_distance > distances[city]:
            continue

        for neighbor, road_distance in graph[city]:
            new_distance = current_distance + road_distance

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                heapq.heappush(heap, (new_distance, neighbor))

    return -1


print(shortest_distance(graph, "Pune", "Mumbai"))