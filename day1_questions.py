#day1 questions 

"""Q1. Fruit prices. Make a dict of 3 fruits and their prices
Print the price of one fruit, add a 4th fruit, change one price, delete one fruit, 
then print the dict and its length."""

# grocery={"apple":20 ,"banana":12 , "kiwi":60  }
# print(grocery.get("apple"))
# grocery["orange"]=15
# grocery["apple"]=21
# del grocery["kiwi"]
# print(grocery,len(grocery))

"""[ ] Q2. Phone book. Make a dict of 5 names to phone numbers. 
Ask the user for a name with input() 
and print the number, or not found if it isn’t there. Use .get()."""

# directory={"alok":123,"agam":456,"gayo":789,"ron":112,"ham":987}
# key=input()
# if key in directory:
#     print (directory.get(key))
# else:
#     print("NOT FOUND")

"""[ ] Q3. Tuple basics. Make a tuple of your 5 favourite numbers. 
Print the first item, the last item and the length.
Then try to change one item and read the error message."""

# t=(1,2,3,4,5)
# print(t[0])
# print(t[-1])
# print(len(t))

"""[ ] Q4. Remove duplicates. 
Turn [3, 1, 3, 2, 1, 5] into a list with no repeats, sorted smallest first."""

# print(sorted(set([3,1,3,2,1,5])))

"""[ ] Q5. Sum and average. Write stats(nums) that returns the sum and the average as a tuple. 
Unpack the result into two variables and print them."""

# def stats(nums):
#     summ=0  #dont use global summ
#     for i in nums:
#         summ+=i
#     avg=summ/len(nums)
#     return summ,avg
# t=(1,2,3,4,5,6,6,7)
# summ,average=stats(t)
# print(summ)
# print(average)

"""[ ] Q6. Set maths.
With a = {1, 2, 3, 4, 5} and b = {4, 5, 6, 7}, 
print what is in either, in both, only in a, and in exactly one"""

# a = {1, 2, 3, 4, 5}
# b = {4, 5, 6, 7}
# print(a | b)
# print(a & b)
# print(a-b)
# print(a^b)

"""[ ] Q7. Word counter. Ask for a sentence and print how many times each word appears.
Treat The and the as the same word"""

# sentence=input().lower()
# words=sentence.split()
# counts={}
# for ch in words :
#     counts[ch]=counts.get(ch,0) +1
# print(counts)

"""[ ] Q8. Common friends. ravi = ["amit", "neha", "sam", "zoya"] and 
neha = ["sam", "zoya", "kabir"].
Print the friends they share, and the friends only Ravi has."""

# ravi = ["amit", "neha", "sam", "zoya"]
# neha = ["sam", "zoya", "kabir"]
# print(set(ravi) & set(neha))
# print(set(ravi) - set(neha))

"""[ ] Q9. Flip a dict. Turn {"a": 1, "b": 2, "c": 3} into {1: "a", 2: "b", 3: "c"}.
Do it once with a loop and once with a dict comprehension."""

# original={"a": 1, "b": 2, "c": 3}
# new={}
# for keys,value in original.items():
#     new[value]=keys
# print(new)

# new={value : key for key,value in original.items()}
# print(new)

"""Q10. Vowel counter. For any word, count each vowel separately, 
for example "education" gives {'e': 1, 'u': 1, 'a': 1, 'i': 1, 'o': 1}.
Keep the vowels in a set."""

# words=input().lower()
# vowels={'a','e','i','o','u'}
# counts={}
# for letters in words :
#     if letters in vowels :
#         counts[letters]=counts.get(letters,0) + 1
# print(counts)

""" Q11. Merge shopping lists. home = {"milk": 2, "eggs": 6} and 
hostel = {"eggs": 12, "bread": 1}. 
Make one dict where shared items add up: {"milk": 2, "eggs": 18, "bread": 1}"""

# home = {"milk": 2, "eggs": 6}
# hostel = {"eggs": 12, "bread": 1}
# combined = home.copy()
# for key, value in hostel.items():
#     combined[key] = combined.get(key, 0) + value
# print(combined)   # {'milk': 2, 'eggs': 18, 'bread': 1}

"""[ ] Q12. Topper from tuples. results = [("ravi", 78), ("neha", 91), ("sam", 85)]. 
Build a dict from it, then print the name with the highest marks."""

# results = [("ravi", 78), ("neha", 91), ("sam", 85)]
# marks=dict(results)
# maxx=0
# topper=""
# for key,value in marks.items():
#     if maxx < value:
#         maxx=value
#         topper=key
# print(maxx,topper)

"""Q13. Group by first letter. 
["apple", "ant", "ball", "bat", "cat"] becomes {"a": ["apple", "ant"], "b": ["ball", "bat"], "c": ["cat"]}."""

# old=["apple", "ant", "ball", "bat", "cat"]

# arrange={}
# for word in old :
#     key=word[0]

#     if key not in arrange :
#         arrange[key]=[]
#     arrange[key].append(word)

# print(arrange)

"""Q14. Anagram check. Write is_anagram(a, b) that returns True for "listen" and "silent".
Use dicts to count letters, not sorted()"""


# def is_anagram(a,b):
#     dict1={}
#     dict2={}
#     for letters in a :
#         dict1[letters]=dict1.get(letters,0) + 1
#     # print(dict1)
#     for letters in b :
#         dict2[letters]=dict2.get(letters,0) + 1
#     # print(dict2)
#     if dict1==dict2 :
#         return True
#     else:
#         return False
# a=input().lower()
# b=input().lower()
# print(is_anagram(a,b))

"""[ ] Q15. First unique letter. 
Return the first character that appears only once: "swiss" gives "w", "aabb" gives None."""

# def unique_char(word):
#     target=1
#     dict1={}
#     for letters in word :
#         dict1[letters]=dict1.get(letters,0) + 1
#     for key,value in dict1.items() :
#         if value==target:
#             return key
#     return None
# word=input()
# print(unique_char(word))

"""Passed everything. passed = {"maths": {"ravi", "neha", "sam"},
"physics": {"neha", "sam"}, "english": {"sam", "neha", "zoya"}}.
Print the students who passed every subject, and everyone who passed at least one."""

# passed = {"maths": {"ravi", "neha", "sam"},"physics": {"neha", "sam"}, "english": {"sam", "neha", "zoya"}}
# print(passed["maths"] & passed["physics"] & passed["english"])   # {'neha', 'sam'}
# all_students=passed["maths"] | passed["physics"] | passed["english"]
# print(all_students)

"""Q17. Most common word. 
In a paragraph, find the most frequent word, ignoring case and the punctuation .,!?.
If two words tie, pick the one that comes first alphabetically."""

# para=input().lower()
# paragraph=para.split()
# paragraph.sort()
# word_count={}
# maxx=0
# max_key=''
# for words in paragraph:
#     word = word.strip(".,!?")
#     word_count[words]=word_count.get(words,0) + 1
# for key,values in word_count.items() :
#     if maxx <values:
#         maxx=values
#         max_key=key
# print(max_key)

"""[ ] Q18. Two shops. 
stock = {"shop1": {"pen": 10, "pencil": 5}, "shop2": {"pen": 3, "eraser": 7}}.
Print the total of each item across both shops, and the items that both shops sell."""

# stock = {"shop1": {"pen": 10, "pencil": 5}, "shop2": {"pen": 3, "eraser": 7}}
# total={}
# for shops in stock.values() :
#     for items,quantity in shops.items():
#         if items not in total :
#             total[items]=quantity
#         else:
#             total[items]+=quantity
# common = []

# for item in stock["shop1"]:
#     if item in stock["shop2"]:
#         common.append(item)

# print(total)
# print(common)