"""
Best-First Search on the Romania Map
=====================================
This version uses city names instead of numbers, making the graph
much easier to read and understand.

Since we're ignoring edge weights, every connection has cost = 1.
Best-first search with uniform costs behaves like breadth-first search —
it will find a path in the fewest hops.

The Romania map comes from the classic AI textbook
"Artificial Intelligence: A Modern Approach" (Russell & Norvig).
"""

from ast import If
import heapq


# ---------------------------------------------------------------------------
# Step 1 – Define the graph using city names
# ---------------------------------------------------------------------------

# Each entry is (city_a, city_b) — undirected connection, cost = 1.
"""
We use a list because we need to store multiple road connections in a simple, 
ordered collection where duplicates are allowed and we can easily iterate through all edges 
to build the graph.

Each element inside the list is a tuple because each road connection has exactly two fixed values 
(two cities). A tuple is ideal here because it represents a single, 
unchangeable pair like a connection, and we don’t need to modify it after creation.
"""

ROMANIA_EDGES = [
    ("Oradea",          "Zerind"),
    ("Oradea",          "Sibiu"),
    ("Zerind",          "Arad"),
    ("Arad",            "Sibiu"),
    ("Arad",            "Timisoara"),
    ("Timisoara",       "Lugoj"),
    ("Lugoj",           "Mehadia"),
    ("Mehadia",         "Drobeta"),
    ("Drobeta",         "Craiova"),
    ("Craiova",         "Rimnicu Vilcea"),
    ("Craiova",         "Pitesti"),
    ("Sibiu",           "Rimnicu Vilcea"),
    ("Sibiu",           "Fagaras"),
    ("Rimnicu Vilcea",  "Pitesti"),
    ("Fagaras",         "Bucharest"),
    ("Pitesti",         "Bucharest"),
    ("Bucharest",       "Urziceni"),
    ("Bucharest",       "Giurgiu"),
    ("Urziceni",        "Hirsova"),
    ("Urziceni",        "Vaslui"),
    ("Hirsova",         "Eforie"),
    ("Vaslui",          "Iasi"),
    ("Iasi",            "Neamt"),
]


def build_graph(edges):
    """
    Build an adjacency dictionary from a list of (city_a, city_b) pairs.

    A dictionary is a natural fit here because cities have string names.
    graph["Arad"] will give us the list of cities directly connected to Arad.
    """
    graph = {}

    for city_a, city_b in edges:
        # setdefault creates an empty list the first time we see a city.
        graph.setdefault(city_a, []).append(city_b)
        graph.setdefault(city_b, []).append(city_a)
    
    """
    {'Oradea': ['Zerind', 'Sibiu'], 'Zerind': ['Oradea', 'Arad'], 
    'Sibiu': ['Oradea', 'Arad', 'Rimnicu Vilcea', 'Fagaras'], 
    'Arad': ['Zerind', 'Sibiu', 'Timisoara'], 'Timisoara': ['Arad', 'Lugoj'], 
    'Lugoj': ['Timisoara', 'Mehadia'], 'Mehadia': ['Lugoj', 'Drobeta'], 
    'Drobeta': ['Mehadia', 'Craiova'], 'Craiova': ['Drobeta', 'Rimnicu Vilcea', 'Pitesti'], 
    'Rimnicu Vilcea': ['Craiova', 'Sibiu', 'Pitesti'], 
    'Pitesti': ['Craiova', 'Rimnicu Vilcea', 'Bucharest'], 
    'Fagaras': ['Sibiu', 'Bucharest'], 
    'Bucharest': ['Fagaras', 'Pitesti', 'Urziceni', 'Giurgiu'], 
    'Urziceni': ['Bucharest', 'Hirsova', 'Vaslui'], 'Giurgiu': ['Bucharest'], 
    'Hirsova': ['Urziceni', 'Eforie'], 'Vaslui': ['Urziceni', 'Iasi'], 
    'Eforie': ['Hirsova'], 'Iasi': ['Vaslui', 'Neamt'], 'Neamt': ['Iasi']}
    """

    """
    1. graph.setdefault(city_a, [])
    Checks if city_a already exists in the dictionary graph.
    If it exists → returns its current list of neighbors.
    If it does NOT exist → creates a new empty list [] for that city and returns it.
    2. .append(city_b)
    Adds city_b to that list of neighbors.
    """

    return graph


# ---------------------------------------------------------------------------
# Step 2 – Best-first search (works on string node names)
# ---------------------------------------------------------------------------

def best_first_search(graph, source, target):
    """
    Find a path from `source` to `target` using best-first search.

    Because all edge costs are 1 here, the search expands nodes in
    the order they were discovered — effectively breadth-first.

    Parameters
    ----------
    graph  : adjacency dict  (city → list of neighbouring cities)
    source : str             starting city
    target : str             goal city

    Returns
    -------
    visited_order : list[str]
        Every city we popped from the queue, in the order visited.
        The last entry is `target` if it was reachable.
    came_from : dict[str, str | None]
        Maps each visited city back to the city we came from.
        Use reconstruct_path() to turn this into a route.
    """
    visited    = set()
    came_from  = {source: None}   # source has no predecessor 

    # Priority queue entries: (cost, city)
    # Ties in cost are broken alphabetically by city name (Python compares
    # strings automatically when the first element of the tuple is equal).
    priority_queue = [(0, source)]

    visited_order = []   # the sequence in which cities are fully processed

    while priority_queue:
        current_cost, current_city = heapq.heappop(priority_queue)

        if current_city in visited:
            continue

        visited.add(current_city)
        visited_order.append(current_city)

        if current_city == target:
            break   # found it — no need to explore further

        for neighbour in graph.get(current_city, []):
            if neighbour not in visited:
                neighbour_cost = 1   # all edges have equal weight
                heapq.heappush(priority_queue, (neighbour_cost, neighbour))
                # Record where we came from only on the first discovery.
                if neighbour not in came_from:
                    came_from[neighbour] = current_city

    return visited_order, came_from


def reconstruct_path(came_from, source, target):
    """
    Walk the came_from map backwards to recover the route taken.

    Parameters
    ----------
    came_from : dict produced by best_first_search()
    source    : starting city
    target    : goal city

    Returns
    -------
    path : list[str]  from source to target, or [] if target was not reached
    """
    if target not in came_from:
        return []   # target was never reached

    path = []
    city = target
    while city is not None:
        path.append(city)
        city = came_from[city]

    path.reverse()   # we built it backwards, so flip it
    return path


# ---------------------------------------------------------------------------
# Step 3 – Run it
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    SOURCE = "Arad"
    TARGET = "Bucharest"

    romania = build_graph(ROMANIA_EDGES)

    visited_order, came_from = best_first_search(romania, SOURCE, TARGET)
    route = reconstruct_path(came_from, SOURCE, TARGET)

    # print(romania)
    """
    {'Oradea': ['Zerind', 'Sibiu'], 'Zerind': ['Oradea', 'Arad'], 
    'Sibiu': ['Oradea', 'Arad', 'Rimnicu Vilcea', 'Fagaras'], 
    'Arad': ['Zerind', 'Sibiu', 'Timisoara'], 'Timisoara': ['Arad', 'Lugoj'], 
    'Lugoj': ['Timisoara', 'Mehadia'], 'Mehadia': ['Lugoj', 'Drobeta'], 
    'Drobeta': ['Mehadia', 'Craiova'], 'Craiova': ['Drobeta', 'Rimnicu Vilcea', 'Pitesti'], 
    'Rimnicu Vilcea': ['Craiova', 'Sibiu', 'Pitesti'], 
    'Pitesti': ['Craiova', 'Rimnicu Vilcea', 'Bucharest'], 
    'Fagaras': ['Sibiu', 'Bucharest'], 
    'Bucharest': ['Fagaras', 'Pitesti', 'Urziceni', 'Giurgiu'], 
    'Urziceni': ['Bucharest', 'Hirsova', 'Vaslui'], 'Giurgiu': ['Bucharest'], 
    'Hirsova': ['Urziceni', 'Eforie'], 'Vaslui': ['Urziceni', 'Iasi'], 
    'Eforie': ['Hirsova'], 'Iasi': ['Vaslui', 'Neamt'], 'Neamt': ['Iasi']}
    """

    print(f"Search from {SOURCE} to {TARGET}")
    print("=" * 40)

    print("\nCities explored (in order):")
    for step, city in enumerate(visited_order, start=1):
        marker = "  ← GOAL" if city == TARGET else ""
        print(f"  {step:2}. {city}{marker}")

    print(f"\nRoute found ({len(route) - 1} hops):")
    print("  " + " → ".join(route))