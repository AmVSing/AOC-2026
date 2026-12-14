
dist = {'r' : 0, 'o' : 1, 'y' : 2, 'g' : 3, 'b' : 4, 'v' : 5}

def total_distance(inp: str) -> int:
    travelled: int = 0
    prev_dist: int = dist['r']
    n: int = len(dist)
    for cur in inp:
        travelled += (dist[cur] - prev_dist) % n or n
        prev_dist = dist[cur]
    return travelled


if __name__ == "__main__":
    with open("day2.txt", "r") as file:
        instrs: str = file.read().strip()
        res: int = total_distance(instrs)

    print(res)
