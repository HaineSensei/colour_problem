from collections import deque

# Colors: B=0 (🟦), R=1 (🟥), Y=2 (🟨)
# Key rule: 0+1+2=3, so third_color(a,b) = 3 - a - b
B, R, Y = 0, 1, 2
EMOJI = {B: '🟦', R: '🟥', Y: '🟨'}

def third_color(a, b):
    return 3 - a - b

def successors(state):
    n = len(state)
    for i in range(n - 1):
        if state[i] != state[i + 1]:
            c = third_color(state[i], state[i + 1])
            yield state[:i] + (c, c) + state[i + 2:]

def solved(state):
    return len(set(state)) == 1

def bfs(start):
    queue = deque([(start, (start,))])
    visited = {start}
    while queue:
        state, path = queue.popleft()
        if solved(state):
            return path
        for nxt in successors(state):
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + (nxt,)))
    return None

def fmt(state):
    return ''.join(EMOJI[c] for c in state)

if __name__ == '__main__':
    start = (B, B, R, Y, R)
    print(f"Start: {fmt(start)}")
    path = bfs(start)
    if path:
        print(f"Solved in {len(path) - 1} move(s):")
        for state in path:
            print(f"  {fmt(state)}")
    else:
        print("No solution found.")
