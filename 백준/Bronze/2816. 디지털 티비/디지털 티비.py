
N = int(input())
channel_list = []

for i in range(N):
    channel_list.append(input())

idx_KBS1 = channel_list.index("KBS1")
idx_KBS2 = channel_list.index("KBS2")

if (idx_KBS1 > idx_KBS2):
    idx_KBS2 += 1

print('1'*idx_KBS1, end="")
print('4'*idx_KBS1, end="")
print('1'*idx_KBS2, end="")
print('4'*(idx_KBS2-1), end="")

