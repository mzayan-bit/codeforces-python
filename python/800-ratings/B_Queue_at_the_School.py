import sys

def solve():
    line = sys.stdin.readline().split()
    if not line:
        return
    n, t = map(int, line)
    queue = sys.stdin.readline().strip()
    for _ in range(t):
        queue = queue.replace("BG", "GB")
            
    print(queue)

if __name__ == "__main__":
    solve()