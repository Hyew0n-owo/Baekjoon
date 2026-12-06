import sys
from collections import Counter

word = input()
word = word.upper()

counts = Counter(word)
countsSort = counts.most_common()

if (len(countsSort)==1):
    print(countsSort[0][0])

else:
    firstWord = countsSort[0]
    secondWord = countsSort[1]
    if (firstWord[1] == secondWord[1]):
        print("?")
    else:
        print(firstWord[0])