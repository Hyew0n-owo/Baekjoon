import sys
input = sys.stdin.readline

line = list(map(int, input().split()))
N = line[0]
score = line[1]
P = line[2]
score_list = []
bigger_count = 0

if (N > 0):
    score_list = list(map(int, input().split()))
    if (N == P and score_list[-1] >= score):
        print(-1)
        sys.exit(0)
    
for s in score_list:
    if (s > score):
        bigger_count += 1

print(bigger_count + 1)


