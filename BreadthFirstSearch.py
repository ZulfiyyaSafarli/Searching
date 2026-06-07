"""
Breadth-First Search on the Romania Map
========================================
BFS explores the graph level by level — all cities 1 hop away first,
then all cities 2 hops away, and so on.

Key difference from best-first search:
  - BFS uses a plain queue (deque) — FIFO, no priority
  - Best-first uses a priority queue (heap) — lowest cost first

Data structures used:
  - deque  : fast append/pop from both ends; popleft() gives us FIFO order
  - visited list : prevents revisiting cities
  - came_from dict : lets us reconstruct the route taken
"""

from collections import deque


# ---------------------------------------------------------------------------
# Step 1 – Define the graph using city names
# ---------------------------------------------------------------------------

ROMANIA_EDGES = [
    ("Oradea",         "Zerind"),
    ("Oradea",         "Sibiu"),
    ("Zerind",         "Arad"),
    ("Arad",           "Sibiu"),
    ("Arad",           "Timisoara"),
    ("Timisoara",      "Lugoj"),
    ("Lugoj",          "Mehadia"),
    ("Mehadia",        "Drobeta"),
    ("Drobeta",        "Craiova"),
    ("Craiova",        "Rimnicu Vilcea"),
    ("Craiova",        "Pitesti"),
    ("Sibiu",          "Rimnicu Vilcea"),
    ("Sibiu",          "Fagaras"),
    ("Rimnicu Vilcea", "Pitesti"),
    ("Fagaras",        "Bucharest"),
    ("Pitesti",        "Bucharest"),
    ("Bucharest",      "Urziceni"),
    ("Bucharest",      "Giurgiu"),
    ("Urziceni",       "Hirsova"),
    ("Urziceni",       "Vaslui"),
    ("Hirsova",        "Eforie"),
    ("Vaslui",         "Iasi"),
    ("Iasi",           "Neamt"),
]


def build_graph(edges):
    """
    Build an adjacency dictionary from a list of (city_a, city_b) pairs.

    Returns
    -------
    graph : dict[str, list[str]]
        e.g. {"Arad": ["Zerind", "Sibiu", "Timisoara"], ...}
    """
    graph = {}
    for city_a, city_b in edges:
        graph.setdefault(city_a, []).append(city_b)
        graph.setdefault(city_b, []).append(city_a)
    return graph


# ---------------------------------------------------------------------------
# Step 2 – BFS
# ---------------------------------------------------------------------------

def bfs(graph, source, target):
    """
    Breadth-first search from `source` to `target`.

    BFS guarantees the SHORTEST path (fewest hops) because it always
    fully explores the current level before moving to the next.

    Parameters
    ----------
    graph  : adjacency dict  (city → list of neighbouring cities)
    source : str             starting city
    target : str             goal city

    Returns
    -------
    visited_order : list[str]  cities processed in BFS order
    came_from     : dict[str, str | None]  used to reconstruct the route
    """
    visited   = set()
    came_from = {source: None}   # source has no predecessor

    # deque gives us an efficient FIFO queue.
    # popleft() takes from the front → oldest entry first (level by level).
    queue = deque([source])
    visited.add(source)

    visited_order = []

    while queue:
        current_city = queue.popleft()   # always take the oldest entry
        visited_order.append(current_city)

        if current_city == target:
            break

        for neighbour in graph.get(current_city, []):
            if neighbour not in visited:
                visited.add(neighbour)         # mark NOW to avoid duplicates
                came_from[neighbour] = current_city
                queue.append(neighbour)        # explore later (end of queue)

    return visited_order, came_from


def reconstruct_path(came_from, target):
    """
    Walk came_from backwards from target to source to get the full route.
    """
    if target not in came_from:
        return []

    path = []
    city = target
    while city is not None:
        path.append(city)
        city = came_from[city]

    path.reverse()
    return path


# ---------------------------------------------------------------------------
# Step 3 – Run it
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    SOURCE = "Arad"
    TARGET = "Bucharest"

    romania = build_graph(ROMANIA_EDGES)

    visited_order, came_from = bfs(romania, SOURCE, TARGET)
    route = reconstruct_path(came_from, TARGET)

    print(f"BFS from {SOURCE} to {TARGET}")
    print("=" * 40)

    print("\nCities explored (in order):")
    for step, city in enumerate(visited_order, start=1):
        marker = "  ← GOAL" if city == TARGET else ""
        print(f"  {step:2}. {city}{marker}")

    print(f"\nShortest route ({len(route) - 1} hops):")
    print("  " + " → ".join(route))