"""[ ] Q1. Letters from a magazine. 
Write can_construct(note, magazine). 
Return True if you can make note by cutting letters out of magazine, where each letter can be used once."""

def can_construct(note,magazine):
    count=0
    new_magazine=list(magazine)
    for word in note :
        if word in new_magazine :
            count+=1
            new_magazine.remove(word)
    if len(note)==count :
        return True
    return False

"""[ ] Q2. How many “balloon”s. 
Write max_balloons(text): 
how many times can you spell the word balloon using the letters of text, each letter once?"""

# def max_balloons(text):
#     letters = list(text)
#     count = 0
#     while True:
#         for ch in "balloon":
#             if ch in letters:
#                 letters.remove(ch)     
#             else:
#                 return count           
#         count += 1                     
# print(max_balloons("nlaebolko"), max_balloons("loonbalxballpoon"), max_balloons("leetcode"))   # 1 2 0

"""Group the anagrams. 
Write group_anagrams(words): 
put words made of the same letters into one group."""

"""["eat", "tea", "tan", "ate", "nat", "bat"]"""
def group_anagrams(words):
    l=[]
    used=set()
    for i in range(len(words)) :
        if i in used :
            continue
        group=[words[i]]
        dict1={}
        for ch in words[i] :
            dict1[ch]=dict1.get(ch,0) + 1
        for j in range(i+1,len(words)):
            dict2={}
            for ch1 in words[j] :
                dict2[ch1]=dict2.get(ch1,0) + 1
            if dict1==dict2 :
                used.add(j)
                group.append(words[j])
        l.append(group)
    return l 
group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])


"""Q4. Top k frequent. Write top_k(nums, k): 
return the k numbers that appear most often."""

"""[1, 1, 1, 2, 2, 3]"""
def top_k(nums,k):
    l=[]
    count={}
    for i in nums :
        count[i]=count.get(i,0)+1
    order=sorted(count,key=count.get,reverse=True)
    for x in order[:k] :
        l.append(x)
    return l
print(top_k([1, 1, 1, 2, 2, 3], 2), top_k([1], 1))   # [1, 2] [1]

