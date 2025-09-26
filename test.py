#1. Positive and Negative Split
#Given a list of integers, separate them into two lists: one with positive numbers and
#another with negative numbers.
numbers=[3,13,15,17,19,25,17,19,33,22,9,5,-1,-2,-3,-7,5,7,9,-22,-6,7]
A=[]
B=[]
for num in numbers: 
    if num<0:
        A.append(num)
    else:
        B.append(num)
print("A=",A)#A is a negative number list
print("B=",B)#B is a positive number list
#2. Second Largest Finder
#Write a program to find the second largest element in a list without using built-in max()
#twice or sorting functions.
numbers=[3,13,15,17,19,25,17,19,33,22,9,5,-1,-2,-3,-7,5,7,9,-22,-6,7]
first =numbers[0]
second=None
for num in numbers:
    if num > first:
        second = first
        first = num
    elif  (second is None or num > second) and num != first:
        second = num

if second is None:
    print("No second largest element found")
else:
    print("Second largest element is:", second)
##Tuples
#1. Tuple Max Finder
#Given a tuple of numbers, find the maximum and minimum using loops.
# Tuple Max Finder using loop

numbers=[3,13,15,17,19,25,17,19,33,22,9,5,-1,-2,-3,-7,5,7,9,-22,-6,7]

max_num =numbers[0]
min_num =numbers[0]

for num in numbers:
    if num > max_num:
        max_num = num
    if num < min_num:
        min_num = num

print("MAx_number:", max_num)
print("Min_numbers:", min_num)
#2. Index Lookup
#Given a tuple, print the index of the first occurrence of a given element without using
#tuple.index().
# Index Lookup without using tuple.index()

numbers=(0,2,3,8,4,6,88,20,44,30)
target = 20

found_index = -1 

for i in range(len(numbers)):
    if numbers[i] == target:
        found_index = i
        break  

if found_index == -1:
    print("No found")
else:
    print(f"{target} 1st found index:", found_index)
#1. Unique Words Extractor
#Given a sentence, extract all unique words using a set.
# Unique Words Extractor using set

sentence = "I love to travel and I love mathematics"

words = sentence.split()

unique_words = set(words)

print("Unique words are:", unique_words)








