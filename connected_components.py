graph = {
    "1":["2","4"],
    "2":["1","3"],
    "3":["4","2"],
    "4":["3","1"],
    "5":["6"],
    "6":["5"]
    }

component = []
count = 0
def dfs(graph, source):
    visited = set()
    stack = [source]
    while stack:
        number = stack.pop()
        if number not in visited:
            component.append(number)
            visited.add(number)
            for neighbour in reversed(graph.get(number,[])):
                stack.append(neighbour)

for item in graph:
    if item not in component:
        count += 1
        dfs(graph,item)

print("The number of components in a graph is", count)