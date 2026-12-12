import sys
input = sys.stdin.readline

P = int(input())

for i in range(P):
    P_list = list(map(int, input().split()))
    P_first = P_list[0]
    P_list = P_list[1:]
    result = 0
    for k in range(20):
        k_taller_count = sum(1 for other in P_list[0:k] if other > P_list[k])
        result += k_taller_count
    print(P_first, result)

