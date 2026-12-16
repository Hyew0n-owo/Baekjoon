import sys
input = sys.stdin.readline

while True:
    password = input().strip()
    good_password = True
    if (password == "end"):
        break
    if not any(v in password for v in "aeiou"):
        good_password = False
    vowel_count = 0
    consonant_count = 0
    for i in range(len(password)):
        i = password[i]
        if (i in "aeiou"):
            vowel_count += 1
            consonant_count = 0
        else:
            vowel_count = 0
            consonant_count += 1
        if ((vowel_count == 3) or (consonant_count) == 3):
            good_password = False
    for i in range(len(password) - 1):
        c = password[i]
        if ((c == password[i+1]) and (c != "e") and (c != "o")):
            good_password = False
    if (good_password == True):
        print(f"<{password}> is acceptable.")
    else:
        print(f"<{password}> is not acceptable.")
