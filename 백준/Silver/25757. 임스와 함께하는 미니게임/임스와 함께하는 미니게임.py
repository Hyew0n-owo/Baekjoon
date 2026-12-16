import sys
input = sys.stdin.readline

answer = list(input().split())
N = int(answer[0])
game = answer[1]
name = set()

for i in range(N):
    name.add(input().strip())

if (game == "Y"):
    count = len(name) // 1
elif (game == "F"):
    count = len(name) // 2
elif (game == "O"):
    count = len(name) // 3

print(count)