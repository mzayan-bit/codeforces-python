import sys

def solve():
    line = sys.stdin.readline().strip()
    if not line:
        return
    
    length = len(line) 
    
    count = 0 
    for i in range(length):
        if line[i] == "4" or line[i] == "7":
            count += 1
    if count == 7 or count == 4:
        print("YES")
    else:
        print("NO")

if __name__ == "__main__":
    solve()