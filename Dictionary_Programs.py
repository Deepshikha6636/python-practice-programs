# #Create Dictionary
# student2 = dict(name="Riya", age=21, course="Java")
# print(student2)  # {'name': 'Riya', 'age': 21, 'course': 'Java'}
#
# #Access Values
# student = {"name": "Amit", "age": 20, "course": "Python"}
#
# print(student["name"])            # Amit
# print(student.get("age"))
# # student["city"] raises a KeyError if the key doesn’t exist, while get() doesn’t. Use get() when the key might be missing.
#
# # Loop through keys and values
# for key, value in student.items():
#     print(key, ":", value)
#
# print(student.keys())     # dict_keys(['name', 'age', 'course'])
# print(student.values())   # dict_values(['Amit', 20, 'Python'])
#
# #Add or update value
# student = {"name": "Amit", "age": 20, "course": "Python"}
#
# # Add a new key
# student["city"] = "Pune"
#
# # Update an existing key
# student["age"] = 21
#
# # Update several at once
# student.update({"course": "Data Science", "grade": "A"})
#
#
# #Delete Element
# # del student["city"]              # delete by key
# # removed = student.pop("grade")   # delete and return the value
# # print(removed)                   # A
# #
# # student.pop("phone", None)       # safe: no error if key is missing
# #
# # last = student.popitem()         # removes the last inserted pair
# # print(last)                      # ('course', 'Data Science')
#
# #@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# #Iteration through dictionary
# for key in student:
#     print(key)
#
# # same thing, more explicit:
# for key in student.keys():
#     print(key)
# #___________________________________________________
# for value in student.values():
#     print(value)
# #______________________________________________
#
# for key, value in student.items():
#     print(key, ":", value)
#
# #_______________________________________________
#
# for i, (key,value) in enumerate(student.items(),start=1):
#     print(i,key,value)
# #______________________________________________________________
# upper={key:str(value).upper() for key,value in student.items()}
# print(upper)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#6.Character frequency using dictionary
#text = "programming"
freq = {}

# for ch in text:
#     freq[ch] = freq.get(ch, 0) + 1
#
# print(freq)
# # {'p': 1, 'r': 2, 'o': 1, 'g': 2, 'a': 1, 'm': 2, 'i': 1, 'n': 1}
# #________________________________________________________________
# 3. Using if/else instead of get()
#
# python
# freq = {}
# for ch in "programming":
#     if ch in freq:
#         freq[ch] += 1
#     else:
#         freq[ch] = 1
# #_______________________________________________________
# This does the same thing, just more explicitly.
#
# 4. Using Counter
#
# python
# from collections import Counter
#
# print(Counter("programming"))
# # Counter({'r': 2, 'g': 2, 'm': 2, 'p': 1, 'o': 1, 'a': 1, 'i': 1, 'n': 1})
# #______________________________________________________________________________________________
# Common variations
#
# Ignore spaces and case (useful for sentences):
#
# python
# text = "Hello World"
# freq = {}
# for ch in text.lower():
#     if ch != " ":
#         freq[ch] = freq.get(ch, 0) + 1
# print(freq)
# # {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}
#_____________________________________________________________________
# Count only letters (skips spaces, digits and punctuation):
# for ch in text.lower():
#     if ch.isalpha():
#         freq[ch] = freq.get(ch, 0) + 1
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#7.Word frequency using dictionary
# text="Hello how are you you are the best"
# words=text.lower().split()
# counts={}
# for word in words:
#     counts[word]=counts.get(word,0)+1
# print(counts)
# #_______________________________________________________
# from collections import Counter
# print(Counter(text.lower().split()))
#Counter lists the most frequent words first, while your dictionary keeps the order of first appearance.
#_____________________________________________________________________
# # 8.Key with maximum value
# text = "Hello how are you you are the best"
# words=text.lower().split()
# counts={}
# for word in words:
#     counts[word]=counts.get(word,0)+1
# print(counts)
# max_key=max(counts,key=counts.get)#key=counts.get tells max() to compare each key by its count instead.
# print(max_key,counts[max_key])
#_________________________________________________________________________________________________________________
# max(counts) loops over a dict’s keys, so by default it compares the keys themselves, not their counts:
# python
# max(counts)   # 'cherry'  -> alphabetically last key, a coincidence here
# You want the key whose value is the largest. key=counts.get tells max() to compare each key by its count instead.
#__________________________________________________________________________
#Key with minimum value
# text = "Hello how are you you are the best"
# words=text.lower().split()
# counts={}
# for word in words:
#     counts[word]=counts.get(word,0)+1
# print(counts)
# min_key=min(counts,key=counts.get)#Without key=counts.get, min() compares the dictionary keys themselves instead of their
# # values. You get the smallest key, not the key with the smallest count.
# print(min_key,counts[min_key])
#_________________________________________________________________________________

#Sort by key
counts={'hello': 1, 'how': 1, 'are': 2, 'you': 2, 'the': 1, 'best': 1}

#Sortby key
# print(sorted(counts))# Sorted list of keys
# print(dict(sorted(counts.items())))#Sorted dict(key value pair)
# print(dict(sorted(counts.items(),reverse=True)))#
print(dict(sorted(counts.items(),key=lambda kv:kv[1])))
#Sort by value
# print(sorted(counts, key=counts.get))#Sorted by value
# print(dict(sorted(counts.items(),key=lambda kv:kv[1])))#Sorted by value dict key value pair
# print(dict(sorted(counts.items(),key=lambda kv:kv[1],reverse=True)))
# print(sorted(counts.items(), key=lambda kv:(kv[1],kv[0])))
#key=lambda kv: kv[1] tells sorted() to compare the second item of each tuple, which is the value.
# sorted() never changes the original dict. It returns a new list, so wrap it in dict(...) if you want a dict back.
# Dicts keep insertion order in Python 3.7+, so the rebuilt dict stays in the sorted order.
# For a tie on value, you can add a second sort criterion with a tuple, such as key=lambda kv: (kv[1], kv[0]), which sorts by value and then by key.

#_____________________________________________________________________________________________________

# 12.Merge two dictionaries
# d1 = {"a": 1, "b": 2}
# d2 = {"b": 3, "c": 4}
# print(d1|d2)#{'a': 1, 'b': 3, 'c': 4}#Second dictionary value get priority
# print(d2|d1)#{'b': 2, 'c': 4, 'a': 1}
#
# merged = {**d1, **d2}
# print(merged)

# #update() (modifies the original dict)
# d1.update(d2)
# print(d1)
#
# #In this originaldictionary got update if you wanto keep it unchanged
# merge=d1.copy()
# merge.update(d2)
# print(merge)

#____________________________________________________________________________

#Find unique key
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}
# print(d1.keys()-d2.keys())#{'a'}
# print(d2.keys()-d1.keys())#{'c'}

# print(d1.keys()^d2.keys())#Symmetric Difference#{'a', 'c'}
# print(d1.keys()|d2.keys())#Union#{'a', 'c', 'b'}
# print(d1.keys()&d2.keys())#Intersection#{'b'}
# #
# print(d1.items()^d2.items())#Unique key-value pair#{('a', 1), ('b', 2), ('c', 4), ('b', 3)}
# print(d1.items()|d2.items())#{('a', 1), ('c', 4), ('b', 2), ('b', 3)}
# print(d1.items()&d2.items())#set()
#
# #Get unique entry as dictionary
# d1 = {"a": 1, "b": 2}
# d2 = {"b": 3, "c": 4}
# d3={k:d1[k] for k in d1.keys()-d2.keys()}
# print(d3)

# Notes
# dict.keys() supports set operations directly, so you don’t need to wrap it in set().
# The results are sets, so the order isn’t guaranteed. Use sorted(...) if you need a stable order.
# If you meant keys whose values are unique, such as {"a": 1, "b": 2, "c": 1}, use Counter:

# from collections import Counter
# d = {"a": 1, "b": 2, "c": 1}
# vc = Counter(d.values())
# print(vc)
# print([k for k,v in d.items()if vc[v]==1])

#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#17.Convert two lists into dictionary
keys = ["a", "b", "c"]
values = [1, 2, 3]
# result=dict(zip(keys,values))
# print(result)
#_________________________________________________________________________________

# keys = ["a", "b", "c"]
# values = [1, 2, 3]
# result={k:v for k,v in zip(keys,values)}
# print(result)

#_________________________________________________________________________________
#Using enumerate loop

# keys = ["a", "b", "c"]
# values = [1, 2, 3]
# result={}
# for i in range(len(keys)):
#     result[keys[i]]=values[i]
# print(result)
#____________________________________________________________________________
#d = {"a": 1, "b": 2, "c": 3}

# keys = list(d.keys())
# values = list(d.values())
#
# print(keys)     # ['a', 'b', 'c']
# print(values)   # [1, 2, 3]


#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#19.Reverse key/value
# d = {"a": 1, "b": 2, "c": 3}
# result={v:k for k,v in d.items()}
# print(result)

# Duplicate values collapse. Keys must be unique, so if two keys share a value, the last one wins:

# d = {"a": 1, "b": 2, "c": 1}
# {v: k for k, v in d.items()}
# {1: 'c', 2: 'b'}   ('a' is lost)

#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

#20.Find missing keys
# d1 = {"a": 1, "b": 2, "c": 3}
# d2 = {"b": 20, "c": 30, "d": 40}
# d1.keys() - d2.keys()    # {'a'}  -> in d1, missing from d2
# d2.keys() - d1.keys()    # {'d'}  -> in d2, missing from d1

#______________________________________________________________________________________

# [k for k in d1 if k not in d2]    # ['a']

#______________________________________________________________________________________
# #21.Compare two dictionaries
# d1 = {"a": 1, "b": 2, "c": 3}
# d2 = {"a": 1, "b": 20, "d": 4}
# print(d1==d2)
# #__________________________________________________
# #
# d1 = {"a": 1, "b": 2}
# d2 = {"b": 2, "a": 1}
#
# print(d1 == d2)   # True
# print(d1 != d2)   # False

#_____________________________________________________
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#Access nesyted dictionary
# data = {
#     "user1": {"name": "Asha", "age": 25, "address": {"city": "Pune", "zip": "411001"}},
#     "user2": {"name": "Ravi", "age": 30, "address": {"city": "Delhi", "zip": "110001"}},
# }
# #Values Access(Not safe when value not access
# print(data["user1"]["name"])
# print(data["user1"]['address']["city"])
#
# #Access values(Safe whaen key not present)
# data.get("user3", {}).get("name")                       # None
# data.get("user1", {}).get("address", {}).get("city")    # 'Pune'
# data.get("user3", {}).get("name", "Unknown")            # 'Unknown'


# we use data.get("user3", {}) If key doesn’t exist, return the default {} (an empty dict) instead of raising KeyError
# "user3" isn’t in data, so this step returns {}.With {}, there is no "name" key,
# so .get() returns None instead of raising an error.

# Why the {} matters
# Without the default, step 1 returns None for a missing key, and the second call fails:

# data.get("user1", {}).get("phone")            # None      (phone missing)
# data.get("user3", {}).get("name", "Unknown")  # 'Unknown' (custom fallback)

#________________________________________________________________________________________
# #Create dictionary
# from collections import defaultdict
#
# def tree():
#     return defaultdict(tree)
#
# t = tree()
# t["a"]["b"]["c"] = 1
# # t -> {'a': {'b': {'c': 1}}}


#_________________________________________________________________________________saurabhs@appinventiv.com

#Delete data
# data = {
#     "user1": {"name": "Asha", "age": 25, "address": {"city": "Pune", "zip": "411001"}},
#     "user2": {"name": "Ravi", "age": 30, "address": {"city": "Delhi", "zip": "110001"}},
# }
#
# #Unsafe delete(Give error when key does not exist)
# # del data["user1"]["address"]
# # print(data)
# _____________________________________________________________
#Safe Delete

# data["user1"]["address"].pop("zip", None)

#_______________________________________________________________
#Update Dictionary
# data = {
#     "user1": {"name": "Asha", "age": 25, "address": {"city": "Pune", "zip": "411001"}},
#     "user2": {"name": "Ravi", "age": 30, "address": {"city": "Delhi", "zip": "110001"}},
# }
#
# #1. Update a single value
# data["user1"]["name"]="Mohan"
# data["user1"]["address"]["city"]="Himmatnagar"
# print(data)
#
# #2. Add a new nested key
# data["user1"]["address"]["state"]="MH"
#
# #3. Update several keys at once with update()
# data["user1"]["address"].update({"city":"AH","zip":411017})
# print(data)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

#Loop through nested dictionary

# data = {
#     "user1": {"name": "Asha", "age": 25, "address": {"city": "Pune", "zip": "411001"}},
#     "user2": {"name": "Ravi", "age": 30, "address": {"city": "Delhi", "zip": "110001"}},
# }
# for user, info in data.items():
#     for key, value in info.items():
#         print(user, key, value)

#_________________________________________________________________________________________________________