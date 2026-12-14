from collections import Counter

dist = {'r' : 0, 'o': 1, 'y': 2, 'g' : 3, 'b' : 4, 'v' : 5}
def max_dist(instrs: str) -> int:

    counts: dict[str, int] = Counter(instrs) # O(n)
    counts['r'] += 1 # start at 'r'

    total: int = 0
    prev = 'r'

    for col in "rvbgyo":
        count = counts[col]
        if count == 0: continue
        
        total += (dist[col] - dist[prev]) % 6 + 6 * (count - 1)
        prev = col
    return total

if __name__ == "__main__":
    with open("day2.txt") as f:
        print(max_dist(f.read().strip()))
