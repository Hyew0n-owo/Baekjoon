import sys
input = sys.stdin.readline

N, K = map(int, input().split())
country_list = []
K_medal_list = []

for i in range(N):
    medal_list = list(map(int, input().split()))
    country_num = medal_list[0]
    medal_list = medal_list[1:]
    country_list.append(medal_list)
    if (country_num == K):
        K_medal_list = medal_list

count = 0
for j in country_list:
    if(K_medal_list < j):
        count += 1

print(count + 1)
