import sys

def solve():
    n = int(sys.stdin.readline().strip())
    s = sys.stdin.readline().strip()
    
    count = 0
    for i in range(n - 1):
        if s[i] == s[i+1]:
            count += 1
            
    print(count)

if __name__ == "__main__":
    solve()