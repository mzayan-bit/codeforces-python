import sys

def solve():

    input = sys.stdin.readline().split()
    if not input:
        return 

    k = int(input [0])
    n = int(input [1])
    w = int(input [2])

    total_cost = 0 
    for i in range(1,w+1):
        total_cost+=i*k

    borrow = total_cost-n
    if borrow<0:
        print(0)
    else:
        print(borrow)
        
if __name__ == "__main__":

    solve()