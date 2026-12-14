
dist = {'r' : 0, 'o' : 1, 'y' : 2, 'g' : 3, 'b' : 4, 'v' : 5}

def total_distance(inp: str) -> int:
    travelled = 0
    prev = 'r'
    n = len(dist)
    for cur in inp:
        travelled += (dist[cur] - dist[prev]) % n or n
        prev = cur
    return travelled

with open("day2.txt", "r") as file:
    instrs: str = file.read().strip()
    res: int = total_distance(instrs)

print(res)
