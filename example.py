import heapq

def best_first_search(graph, source, target):
    # Purpose: keeps track of cities that are already fully processed.
    visited = set()   # cities we've fully processed
    # Purpose: remembers how we reached each city, so later we can reconstruct the path.
    came_from = {source: None}   # source has no predecessor

    # The frontier — cities discovered but not fully processed yet.
    priority_queue = [(0, source)]
    # Purpose: stores the cities in the exact order they were explored.
    visited_order = []   

    while priority_queue:
        # Purpose: it takes out the next city to explore from the priority queue.
        # heapq.heappop() removes and returns the item with the smallest priority/cost.
        current_cost, current_city = heapq.heappop(priority_queue)

        if current_city in visited:
            continue   # we've already fully processed this city, skip it

        visited.add(current_city)   # mark this city as fully processed
        visited_order.append(current_city)   # record the order of processing

        if current_city == target:
            break   # we've found the target city, no need to explore further
        
        # Purpose: it goes through all cities directly connected to the current city.
        # graph.get(current_city, []) --> Give me the neighbours of current_city.
        # If current_city is not found, return empty list [] instead of error.
        for neighbour in graph.get(current_city, []): 
            if neighbour not in visited:
                neighbour_cost = 1
                heapq.heappush(priority_queue, (neighbour_cost, neighbour))  
                if neighbour not in came_from:
                    came_from[neighbour] = current_city
                     # add neighbour to the frontier

    return visited_order, came_from


        