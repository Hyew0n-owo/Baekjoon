import sys
input = sys.stdin.readline

while True:
    nums = list(map(int, input().split()))
    nums.sort()
    if (all(nums) == 0):
        break
    else:
        c = nums[0]
        b = nums[1]
        a = nums[2]
        if (a < b + c):
            if ((a==b)&(b==c)):
                print("Equilateral")
            elif ((a==b)|(b==c)):
                print("Isosceles")
            else:
                print("Scalene")
        else:
            print("Invalid")