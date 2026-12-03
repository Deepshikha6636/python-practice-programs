#Q. Write a function to find out duplicate words in a given string?
# def find_duplicate_words(text):
#     words = text.lower().split()
#     word_count = {}
#
#     for word in words:
#         word_count[word] = word_count.get(word, 0) + 1
#
#     for word, count in word_count.items():
#         if count > 1:
#             print(word)
#
#
# text = "Python is easy and Python is powerful"
# find_duplicate_words(text)

#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

#Swap two numbers
# a = 10
# b = 20
#
# a, b = b, ax
#
# print("a =", a)
# print("b =", b)

#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#Calculate factorial of number
# num = 5
# factorial = 1
#
# for i in range(1, num + 1):
#     factorial = factorial * i
#
# print("Factorial of", num, "is", factorial)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#Write a program to check whether a number is prime.
# def prime(num):
#     for i in range(2,num):
#         if num%i==0:
#             print("Not prime")
#             break
#     else:
#          print("prime")
# prime(12)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#Write a program to print all prime numbers in a given range.

# def prime(num):
#     a=[]
#     for n in range(2,num+1):
#         for i in range(2,n):
#             if n%i==0:
#                 break
#         else:
#             print("prime")
#             a.append(n)
#     print(a)

# prime(100)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#Write a program to find the sum of digits of a number.
# num = 12345
# sum = 0
#
# while num > 0:
#     digit = num % 10
#     sum = sum + digit
#     num = num // 10
#
# print("Sum of digits:", sum)

#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#Write a program to reverse a number.
# num = 12345
# reverse = 0
#
# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10
#
# print("Reverse of number:", reverse)

#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# Write a program to check whether a number is a palindrome.
# def palindrom(num):
#     reverse=0
#     num1=num
#     while num1>0:
#         digit=num1%10
#         reverse=reverse*10+digit
#         num1=num1//10
#     print(reverse)
#     print(num)
#     if num==reverse:
#         print("palindrom")
#     else:
#         print("Not Palindrom")
# palindrom(12321)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#Day2
# Write a program to check whether a number is an Armstrong number.
#An Armstrong number is a number where the sum of each digit raised to the power of the number of digits is equal to the original number.
#
# def arm(num):
#     sum=0
#     count=0
#     num1=num
#     num2=num
#     while num1>0:
#         num1=num1//10
#         count=count+1#len(str(num))
#     print(count)
#
#     while num2>0:
#         digit=num2%10
#         sum=sum+digit**count
#         num2=num2//10
#     if sum==num:
#         print("number is armstrong")
#     else:
#         print("number is not armstrong")
#
# arm(1534)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# 2. String Coding Questions

# These are very common in QA interviews.
# Reverse a string without using [::-1].
# text = "hello"
# reverse = ""
#
# for char in text:
#     reverse = char + reverse
#
# print("Reversed string:", reverse)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

# Check whether a string is a palindrome.

# Count the number of vowels and consonants in a string.
# text = "Hello World"
#
# vowels = 0
# consonants = 0
#
# for char in text:
#     if char.lower() in "aeiou":
#         vowels = vowels + 1
#     elif char.isalpha():#So that it will not include space
#         consonants = consonants + 1
#
# print("Vowels:", vowels)
# print("Consonants:", consonants)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

# Count the number of words in a string.
# text = "Hello how are you"
#
# words = text.split()
#
# count = len(words)
#
# print("Number of words:", count)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

# Count the frequency of each character in a string.
# text = "hello how are you"
# freq = {}
#
# for char in text:
#     if char != " ":
#         b = text.count(char)
#         freq.update({char: b})
#1
# print(freq)62
#----------------------------------------------------------
# text = "hello how are you"
# freq = {}
# for char in text:
#     if char!=" ":
#         if char in freq:
#             freq[char] = freq[char] + 1
#         else:
#             freq[char] = 1
# print(freq)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@


# Find the first non-repeated character in a string.
# text = "swiss"
#
# for char in text:
#     if text.count(char) == 1:
#         print("First non-repeated character:", char)
#         break
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

# Find the duplicate characters in a string.
# text = "hello how are you"
# s=set()#Create Set
# for char in text:
#     if char!=" ":
#         if text.count(char) > 1:
#             print(char)
#             s.add(char)
#
# print(s)

#-------------------------------------------------------------
# text = "programming"
# duplicates = []
#
# for char in text:
#     if text.count(char) > 1 and char not in duplicates:
#         duplicates.append(char)
#
# print(duplicates)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# Remove duplicate characters from a string.
# text = "programming"
# s=""
# for char in text:
#     if char not in s:
#         s=s+char
# print(s)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# Find the duplicate words in a string.
# text = "Hello how are you, you are the best"
#
# words = text.lower().replace(",", "").split()#Without removing the comma, Python sees "you," and "you" as different words.
# duplicates = []
#
# for word in words:
#     if words.count(word) > 1 and word not in duplicates:
#         duplicates.append(word)
#
# print("Duplicate words:", duplicates)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# Remove duplicate words from a string.

#
# text = "Hello how are you, you are the best hello"
# words=text.lower().replace(",","").split()
# s=[]
# for word in words:
#     if word not in s:
#         s.append(word)
# print(s)


# Never use below program because you iterating and removing element from the same list
# text = "Hello how are you, you are the best hello"
# words=text.lower().replace(",","").split()
# for word in words:
#     if words.count(word)>1:
#         words.remove(word)
# print(words)
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
#Remove only first occurence of word from the string
#I cannot understand program not working
# text = "hello how are you, hello you are the best, hello"
#
# words = text.replace(",", "").split()
#
# result = []
#
# for word in words:
#     if words.count(word) > 1:
#         if word in result:
#             result.append(word)
#     else:
#         result.append(word)
#
# print(result)
# #@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# Reverse each word in a sentence.
#
# text = "Hello how are you, you are the best hello"
# words=text.lower().replace(",","").split()
# reverse=[]
# for word in words:
#     reverse.append(word[::-1])
# print(" ".join(reverse))

#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# Reverse the order of words in a sentence.
# text = "Hello how are you, you are the best hello"
# words=text.lower().replace(",","").split()
# reverse_words=words[::-1]
# print(" ".join(reverse_words))
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# Find the longest word in a string.
# text = "Deepshikha you are the best"
# words=text.lower().replace(",","").split()
# count=0
# for word in words:
#     if len(word)>count:
#         count=len(word)
#         max_word=word
# print(max_word)
# print(count)
#_____________________________________________________
# def longest_word(s):
#     words = s.split()
#     return max(words, key=len)
#
# # Example
# sentence = "The quick brown fox jumped over the lazy dog"
# result = longest_word(sentence)
# print("Longest word:", result)
#____________________________________________________________________
#Note: max() returns the first longest word if there's a tie in length
# (e.g., "quick", "brown", "jumped" are all 5 letters — "quick" wins since it appears first).
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# def longest_word(text):
#     words=text.lower().split()
#     max_len=max(len(w) for w in words)
#     return [w for w in words if len(w)==max_len]
# sentence = "Hello how are you, you are the best hello"
# print(longest_word(sentence))

#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

# import re
# s = "Hello, world! It's 2024."
# print(re.findall(r'\b\w+\b', s))#remove all punctuation !',
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

# Find the shortest word in a string.
# def short_word(text):
#     words=text.lower().split()
#     min_len=min(len(w) for w in words)
#     return [w for w in words if len(w)==min_len]
#
# sentence = "The quick brown fox jumped over the lazy dog"
# print(short_word(sentence))
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# Count how many times a particular character occurs.
# def char_count(text):
#     a={}
#     for char in text:
#         if char !=" ":
#             b=text.count(char)
#             a.update({char:b})
#     return a
# sentence = "The quick brown fox jumped over the lazy dog"
# print(char_count(sentence))
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

#Check whether two strings are anagrams.
#Two strings are anagrams if one can be rearranged to form the other, meaning they contain exactly the same characters
# with exactly the same counts. Only the order differs

#_________________________________________________________

# def anagram(a, b):
#     if len(a) != len(b):
#         print("Not anagram")
#         return#return exits the function immediately, so nothing after it runs.
#
#     for char in a:
#         if a.count(char) != b.count(char):
#             print("Not anagram")
#             break
#     else:
#         print("Anagram")
# a="hello123"
# b="olleh123"
# print(anagram(a,b))
#_________________________________________________________________
# def anagram(a,b):
#     if len(a)==len(b):
#         for char in a:
#             if b.count(char)!=a.count(char):
#                 print("Not anagram")
#                 break
#         else:
#             print("anagram")
#
#     else:
#         print("not anagram")


#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

# Find the character with the maximum fequency.
# def max_count(text):
#     count=0
#     max_char=""
#     for char in text.lower():
#         if text.count(char)>count:
#             count=text.count(char)
#             max_char=char
#     return(count, max_char)
# print(max_count("Hello how are you"))
#___________________________________
# def max_char_count(text):
#     freq={}
#     for ch in text:
#         freq[ch]=freq.get(ch,0)+1#freq.get(ch, 0) means: "give me the current count of ch, or 0 if it isn't in the
#         # dictionary yet." Then + 1 adds one, and the result is stored back.
#     return max(freq, key=freq.get)
#
# text="hello how are you"
# print(max_char_count(text))
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@

# Replace a particular character in a string.
# def replace_char(s, old_char, new_char):
#     return s.replace(old_char, new_char)
#
# text = "banana"
# result = replace_char(text, "a", "o")
# print(result))
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# Remove spaces from a string.
# def rem(text):
#     return text.replace(" ","")
# text="   ghj  k   "
# print(rem(text))

# Find all occurrences of a particular word.
# def find_occurrences(text, target):
#     words = text.split()
#
#     for i in range(len(words)):
#         if words[i] == target:
#             print("Found at index:", i)
#
#
# text = "hello how are you hello you are the best hello"
#
# find_occurrences(text, "hello")
#_______________________________________________________________________
# def find_occurrences(text, word):
#     words=text.split()
#     return [i for i,w in enumerate(words) if w==word]
# text = "hello how are you hello you are the best hello"
# print(find_occurrences(text,"are"))
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@