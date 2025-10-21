distance = [
 [0, 10, 15],
 [10, 0, 20],
 [15, 20, 0]
]
path1 = distance[0][1] + distance[1][2] + distance[2][0]
path2 = distance[0][2] + distance[2][1] + distance[1][0]
if path1 < path2:
 print("Shortest path: A → B → C → A")
 print("Total distance:", path1)
else:
 print("Shortest path: A → C → B → A")
 print("Total distance:", path2)
