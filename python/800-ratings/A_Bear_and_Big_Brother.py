import sys

def solve():

    input = sys.stdin.readline()

    if not input:
        return
    
    data = input.split()
    limak = int(data[0])
    bob = int(data[1])

    count = 0 

    while limak<=bob:
        limak*=3
        bob*=2
        count+=1

    print(count)

if __name__ == "__main__":

    solve()