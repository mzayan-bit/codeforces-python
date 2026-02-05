import sys

def solve():
    line = sys.stdin.readline()
    if not line:
        return
    
    x = int(line)
    steps = x // 5
    
    if x % 5 != 0:
        steps += 1
        
    print(steps)

if __name__ == "__main__":
    solve()