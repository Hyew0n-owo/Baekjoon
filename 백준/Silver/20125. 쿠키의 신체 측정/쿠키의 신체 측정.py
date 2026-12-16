import sys
input = sys.stdin.readline

N = int(input())
cookie = []

for i in range(N):
    cookie.append(list(input().strip()))

flag = True
loc_j = 0
loc_k = 0

for j in range(N):
    for k in range(N):
        if (cookie[j][k] == "*" and flag == True):
            loc_j = j
            loc_k = k
            flag = False

print((loc_j+2), (loc_k+1))

hr = loc_j + 1
hc = loc_k

count = 0
for l in range(N):
    if (cookie[hr][l] == "*" and l < hc):
        count += 1
left_arm = count

count = 0
for m in range(N):
    if (cookie[hr][m] == "*" and m > hc):
        count += 1
right_arm = count

count = 0
for p in range(N):
    if (cookie[p][hc] == "*" and p > hr):
        count += 1
waist = count

count = 0
for n in range(N):
    if (cookie[n][hc-1] == "*" and n > hr):
        count += 1
left_leg = count

count = 0
for k in range(N):
    if (cookie[k][hc+1] == "*" and k > hr):
        count += 1
right_leg = count

print(left_arm, right_arm, waist, left_leg, right_leg)