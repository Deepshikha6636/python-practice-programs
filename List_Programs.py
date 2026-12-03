#1.Find largest element
# numbers = [10, 5, 25, 8, 30, 15]
# max=numbers[0]
# for num in numbers:
#     if num>max:
#         max=num
# print(max)
#________________________________________________________________________
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

#2.Find smallest element
# numbers = [10, 5, 25, 8, 30, 15]
#
# min = numbers[0]
#
# for num in numbers:
#     if num < min:
#         min = num
#
# print(min)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#3.Find second largest(without using, sorted,max() function)
# numbers = [10, 5, 25, 8, 30, 15]
#
# largest = numbers[0]
# second_largest = numbers[0]
#
# for num in numbers:
#     if num > largest:
#         second_largest = largest
#         largest = num
#     elif num > second_largest and num != largest:
#         second_largest = num
#
# print("Largest:", largest)
# print("Second largest:", second_largest)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# numbers = [10, 5, 25, 8, 30, 15]
# smallest=numbers[0]
# second_smallest=numbers[0]
#
# for num in numbers:
#     if num<smallest:
#         second_smallest=smallest
#         smallest=num
#     elif num<second_smallest and num!=smallest:
#         second_smallest=num
# print(smallest,second_smallest)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#5.Sum of list
# numbers = [10, 5, 25, 8, 30, 15]
# total=0
# for num in numbers:
#     total+=num
# print(total)
#Ealrilier i used sum, One thing to change: sum is the name of a built-in Python function, and your variable replaces it.
# After sum=0, calling sum(numbers) later in the same script would fail with TypeError:
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

#6.6.Average of list
# numbers = [10, 5, 25, 8, 30, 15]
#
# if len(numbers) == 0:
#     print("List is empty")
# else:
#     total = 0
#     for num in numbers:
#         total += num
#     average = total / len(numbers)
#     print(average)
#ealier in my program i had not written if statement
# 2. Empty list. With numbers = [], your loop never runs, so average is never created and print(average)
# crashes with NameError. If you simply move the division outside the loop,
# you'd get ZeroDivisionError instead. Check for it first:

#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

#7.Count even/odd numbers
# numbers = [10, 5, 25, 8, 30, 15]
# even_count=0
# odd_count=0
# for num in numbers:
#     if num%2==0:
#         even_count+=1
#     else:
#         odd_count+=1
# print("Even:",even_count)
# print("Odd:",odd_count)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@WSQ$2f
#8.Separate even and odd numbers
# numbers = [10, 5, 25, 8, 30, 15]
# even=[num for num in numbers if num%2==0]
# odd=[num for num in numbers if num%2!=0]
# print("Even numbers:",even)
# print("Odd nubers:",odd)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#9.Find duplicate elements
#
# def find_duplicates(numbers):
#     counts = {}
#     for num in numbers:
#         counts[num] = counts.get(num, 0) + 1
#
#     duplicates = []
#     for num, count in counts.items():
#         if count > 1:
#             duplicates.append(num)
#     return duplicates
#
# numbers = [10, 5, 25, 5, 30, 10, 8, 5]
# print(find_duplicates(numbers))
#_________________________________________________________________________
# def find_duplicates(numbers):
#     counts={}
#     for num in numbers:
#         counts[num]=counts.get(num,0)+1
#     return [num for num,count in counts.items() if count>1]
# numbers = [10, 5, 25, 8, 30, 15,10,15]
# print(find_duplicates(numbers))
#_____________________________________________________________________
# def find_duplicates(numbers):
#     seen=set()#
#     duplicates=set()
#     for num in numbers:
#         if num in seen:
#             duplicates.add(num)
#         else:
#             seen.add(num)
#     return duplicates
# numbers = [10, 5, 25, 8, 30, 15,10,15]
# print(find_duplicates(numbers))#it will retuen set which is unordered but if you want ordered then use duplicate as listq
#Sets don’t keep order. That’s why list(duplicates) may return [1, 2] or [2, 1].
# In practice small integers often look sorted, but Python doesn’t guarantee it.
# If you need duplicates in the order they were first found, use a list for the result and check before appending:
# #___________________________________________________________________________
# def find_duplicates(numbers):
#     seen=set()
#     duplicates=[]
#     for num in numbers:
#         if num in seen:
#             if num not in duplicates:
#                 duplicates.append(num)
#         else:
#             seen.add(num)
#     return duplicates
# numbers = [10, 5, 25, 8, 30, 15,10,15]
# print(find_duplicates(numbers))
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# def find_unique(numbers):
#     unique=[num for num in numbers if numbers.count(num)==1]#For every number, count() scans the whole list. That makes it O(n²). It’s short and easy to read, so it’s fine for small lists, but it gets slow when the list is large.
#     return unique
#
# numbers = [10, 5, 25, 8, 30, 15,10,15]
# print(find_unique(numbers))
#___________________________________________________________________
# def find_unique(numbers):
#     counts={}
#     for num in numbers:
#         counts[num]=counts.get(num,0)+1
#     unique=[num for num,count in counts.items() if count==1]#It counts everything in one pass, then filters. That makes it O(n), so it stays fast on large lists.
#     return unique
# numbers = [10, 5, 25, 8, 30, 15,10,15]
# print(find_unique(numbers))
#________________________________________________________________________
# from collections import Counter
#
# def find_unique(numbers):
#     counts = Counter(numbers)
#     return [num for num in numbers if counts[num] == 1]
#
# numbers = [10, 5, 25, 8, 30, 15,10,15]
# print(find_unique(numbers))
#_____________________________________________________________________________
#Sometimes unique means keep each element one time only
# def find_unique(numbers):
#     unique=set()
#     for num in numbers:
#         unique.add(num)
#     return unique
# numbers = [10, 5, 25, 8, 30, 15,10,15]
# print(find_unique(numbers))
# #____________________________________________________________________________

#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# #Reverse list
# def rev_list(numbers):
#     result = []
#     for i in range(1, len(numbers) + 1):
#         result.append(numbers[-i])
#     return result
# numbers = [10, 5, 25, 8, 30, 15,10,15]
# print(rev_list(numbers))
# #__________________________
# numbers = [10, 5, 25, 8, 30, 15,10,15]
# print(numbers[::-1])
#________________________________________________________________________________
# def rev_list(numbers):
#     result = []
#     for i in range(len(numbers) - 1, -1, -1):
#         result.append(numbers[i])
#     return result
#___________________________________________________
# numbers = [10, 5, 25, 8, 30, 15,10,15]
# numbers.reverse()
# print(numbers)
# print(numbers.reverse())#it returns None, beacause this returns nothing only original list modifes.
#____________________________________________________________________________________
#13.Sort without sort()
# numbers = [10, 5, 25, 8, 30, 15,10,15]
# result=[]
# while numbers:
#     smallest = numbers[0]
#     for num in numbers:
#
#         if num<smallest:
#             smallest=num
#     result.append(smallest)
#     numbers.remove(smallest)
# print(result)
#____________________________________________________________
#If you want to keep original list unchanged
# numbers = [10, 5, 25, 8, 30, 15, 10, 15]
# result = []
# arr = numbers[:]
#
# while arr:
#     smallest = arr[0]
#     for num in arr:
#         if num < smallest:
#             smallest = num
#     result.append(smallest)
#     arr.remove(smallest)
#
# print(result)    # [5, 8, 10, 10, 15, 15, 25, 30]
# print(numbers)   # [10, 5, 25, 8, 30, 15, 10, 15]  (unchanged)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#Sort desceding
# def sort_descending(numbers):
#     result=[]
#     arr=numbers[:]
#     while arr:
#         largest=arr[0]
#         for num in arr:
#             if num>largest:
#                 largest=num
#         result.append(largest)
#         arr.remove(largest)
#     return result
# numbers = [10, 5, 25, 8, 30, 15, 10, 15]
# print(sort_descending(numbers))
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# 16.Common elements between two lists
# l1=[1, 15, 45, 18, 30, 15, 10, 15]
# l2=[10, 5, 25, 8, 30, 15, 10, 15]
# l2_set = set(l2)#num1 in l2 scans the whole list every time, so your loop is O(n × m). Converting l2 to a set makes each check fast:
# result = []
# for num1 in l1:
#     if num1 in l2_set and num1 not in result:
#         result.append(num1)
# print(result)
#____________________________________________________________________________________________


# print(list(set(l1) & set(l2)))   # [10, 15, 30] (order not guaranteed)]

#_________________________________________________________________________________________

# 18.Elements only in second list
# l1=[1, 15, 45, 18, 30, 15, 10, 15]
# l2=[10, 5, 25, 8, 30, 15, 10, 15]
# l1_set = set(l1)#num1 in l2 scans the whole list every time, so your loop is O(n × m). Converting l2 to a set makes each check fast:
# result = []
# for num2 in l2:
#     if num2 not in l1_set and num2 not in result:
#         result.append(num2)
# print(result)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@