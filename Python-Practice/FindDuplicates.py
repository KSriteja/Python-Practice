# Write a Python program that takes a list of values and returns only the duplicated values along with how many times each duplicate appears.
from collections import Counter
user_input=input().split(",")
dict1=Counter(user_input)
for i in list(dict1.keys()):
    if dict1[i]==1:
        del dict1[i]
print(dict1)