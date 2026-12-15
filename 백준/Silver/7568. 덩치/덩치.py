import sys
input = sys.stdin.readline

N = int(input())
N_list = []
count_list = []

for i in range(N):
    person = list(map(int, input().split()))
    N_list.append(person)

for j in N_list:
    count = 1
    for k in N_list:
        if (j[0] < k[0] and j[1] < k[1]):
            count += 1
    count_list.append(count)

print(*count_list)
