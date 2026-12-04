import sys
input = sys.stdin.readline

n = 1
N = int(input())

N -= 1

while True:
    if N <= 0:
        break
    N = N - 6*n
    n += 1
    
print(n)
