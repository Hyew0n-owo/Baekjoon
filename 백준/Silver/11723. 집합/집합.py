import sys
input = sys.stdin.readline

S = set()
M = int(input())

def add(x):
    S.add(x)

def remove(x):
    try:
        S.remove(x)
    except KeyError:
        pass ##아니면 discard()로 한 번에 처리

def check(x):
    if (x in S):
        print(1)
    else:
        print(0)

def toggle(x):
    if (x in S):
        remove(x)
    else:
        add(x)

def all():
    empty()
    for i in range(1, 21):
        add(i)

def empty():
    S.clear()

for i in range(M):
    answer = list(input().split())
    answer_function = answer[0]
    try:
        answer_x = int(answer[1])
    except IndexError:
        pass

    if (answer_function == "add"):
        add(answer_x)
    elif (answer_function == "remove"):
        remove(answer_x)
    elif (answer_function == "check"):
        check(answer_x)
    elif (answer_function == "toggle"):
        toggle(answer_x)
    elif (answer_function == "all"):
        all()
    elif (answer_function == "empty"):
        empty()