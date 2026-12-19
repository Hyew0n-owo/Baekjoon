import sys
input = sys.stdin.readline

N = int(input())
switch = list(map(int, input().split()))
student = int(input())
student_list = []

for i in range(student):
    student_list.append(list(map(int, input().split())))

for j in student_list:
    if(j[0] == 1):
        num = j[1]
        mul = num
        while(mul <= N):
            switch[mul - 1] = 1 - switch[mul - 1]
            mul += num

    else:
        num = j[1]
        count = 1
        num -= 1
        switch[num] = 1 - switch[num]
        while(num - count >= 0 and num + count < N and switch[num - count] == switch[num + count]):
            switch[num - count] = 1 - switch[num - count]
            switch[num + count] = 1 - switch[num + count]
            count += 1

for n in range(N):
    if (n % 20 == 0 and n != 0):
        print()
    print(switch[n], end = " ")