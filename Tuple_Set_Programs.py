#Tuple have same opeartion as in list(.index,.count, Access eleemnt)
# 1. Create Tuple
fruits = ("apple", "banana", "cherry")
# print("Tuple:", fruits)

#________________________________________________
# Using tuple()
# letters = tuple("abc")
# print(letters)       # ('a', 'b', 'c')
# #_______________________________________________
# # Single-element tuple: the comma is required
# single = (5,)
# not_tuple = (5)
# #_________________________________________________
# ## Unpacking
# a, b, c, d, e = fruits
# print(a, e)                     # apple orange
# #@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# # 2. Access(same as list
# print("First:", fruits[0])
# print("Last:", fruits[-1])

# 3. Convert to list(We cannot modify tuple so first we convert tuple into list modify tuple and again convert tuple into list)
# fruit_list = list(fruits)
# fruit_list.append("mango")
# print("List:", fruit_list)
# fruits=tuple(fruit_list)
# print(fruits)
#_______________________________________________________________________
#Find duplicate usinfg tuple
#You can loop over a tuple exactly like a list. The only difference is that the result is converted back to a tuple at the end.
# numbers = (10, 5, 25, 5, 30, 10, 8, 5)
#
# counts = {}
# for num in numbers:
#     counts[num] = counts.get(num, 0) + 1
#
# duplicates = tuple(num for num, count in counts.items() if count > 1)
# print(duplicates)   # (10, 5)
#____________________________________________________________________
# numbers = (10, 5, 25, 5, 30, 10, 8, 5)
#
# seen = set()
# duplicates = set()
# for num in numbers:
#     if num in seen:
#         duplicates.add(num)
#     else:
#         seen.add(num)
#
# print(tuple(duplicates))   # (10, 5) (order not guaranteed)
#___________________________________________________________________
# 4.Find duplicates using tuple
# 5.Set union
# 6.Set intersection
# 7.Set difference
# 8.Symmetric difference

a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7}

print("Union:", a | b)
print(a.union(b))

print("Intersection:", a & b)
print(a.intersection(b))

print("Difference (a-b):", a - b)
print(a.difference(b))

print("Symmetric difference:", a ^ b)
print(a.difference(b))

#___________________________________________________________________
# 9.Remove duplicates using set
# 10.Common elements using set(Intersection)
# 11.Compare two sets
# 12.Check subset/superset
numbers = [10, 5, 25, 5, 30, 10, 8, 5]
print(list(set(numbers)))

#______________________________________________________________
# l1 = [1, 15, 45, 18, 30, 15, 10, 15]
# l2 = [10, 5, 25, 8, 30, 15, 10, 15]
#
# common = set(l1) & set(l2)
# print(common)             # {10, 15, 30}
# print(list(common))       # as a list

#_________________________________________________________________

a = {1, 2, 3}
b = {3, 2, 1}
c = {1, 2, 4}

print(a==b)
print(a!=b)