# Task 6: Informed Search Algorithm (A*)
import heapq

# State Space with actual weights (g) from Diagram (a) [cite: 286, 330-367]
weighted_graph = {
    'Glogow': [('Poznań', 90), ('Leszno', 45), ('Wrocław', 140)],
    'Poznań': [('Glogow', 90), ('Bydgoszcz', 140), ('Konin', 120)],
    'Leszno': [('Glogow', 45), ('Poznań', 140), ('Kalisz', 100)],
    'Bydgoszcz': [('Poznań', 140), ('Włocławek', 110)],
    'Włocławek': [('Bydgoszcz', 110), ('Konin', 120), ('Plock', 55)],
    'Konin': [('Poznań', 120), ('Włocławek', 120), ('Łódź', 120)],
    'Plock': [('Włocławek', 55), ('Warsaw', 130)],
    'Wrocław': [('Glogow', 140), ('Opole', 100)],
    'Kalisz': [('Leszno', 100), ('Łódź', 160)],
    'Łódź': [('Konin', 120), ('Kalisz', 160), ('Warsaw', 150), ('Radom', 165), ('Katowice', 128)],
    'Warsaw': [('Plock', 130), ('Łódź', 150), ('Radom', 105)],
    'Opole': [('Wrocław', 100), ('Częstochowa', 118), ('Katowice', 80)],
    'Częstochowa': [('Opole', 118), ('Katowice', 80)],
    'Katowice': [('Opole', 80), ('Częstochowa', 80), ('Łódź', 128), ('Kraków', 85)],
    'Radom': [('Warsaw', 105), ('Łódź', 165), ('Kielce', 82)],
    'Kielce': [('Radom', 82), ('Kraków', 120)],
    'Kraków': [('Katowice', 85), ('Kielce', 120)]
}

# Heuristic Function (h) from Diagram (b) - Straight-line distances to Plock [cite: 290-328, 374]
h_to_plock = {
    'Glogow': 200, 'Poznań': 150, 'Bydgoszcz': 90, 'Włocławek': 44,
    'Plock': 0, 'Konin': 96, 'Leszno': 160, 'Kalisz': 130,
    'Łódź': 95, 'Warsaw': 95, 'Radom': 140, 'Kielce': 180,
    'Kraków': 220, 'Katowice': 200, 'Częstochowa': 190, 'Wrocław': 210, 'Opole': 230
}

def a_star_search(start, goal):
    # Open Container: Priority Queue stores (f, g, current_node, path) [cite: 375]
    open_container = [(h_to_plock[start], 0, start, [start])]
    closed_container = set()

    while open_container:
        f, g, node, path = heapq.heappop(open_container)

        if node == goal:
            return path, g

        if node not in closed_container:
            closed_container.add(node)
            for neighbor, weight in weighted_graph.get(node, []):
                if neighbor not in closed_container:
                    new_g = g + weight
                    # f(n) = g(n) + h(n) [cite: 375]
                    new_f = new_g + h_to_plock[neighbor]
                    heapq.heappush(open_container, (new_f, new_g, neighbor, path + [neighbor]))
    return None

if __name__ == "__main__":
    path, distance = a_star_search('Glogow', 'Plock')
    print(f"A* Path Found: {' -> '.join(path)}")
    print(f"Total Road Distance: {distance} km")