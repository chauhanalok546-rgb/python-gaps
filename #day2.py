#day2
# nums=[1,2,3,4,5,1,2,3,6,68,0]
# arr={}
# for keys in nums :
#     arr[keys]=arr.get(keys,0) +1
# print(arr)

# freq={}
# nums=[1,2,3,4,5,1,2,3,6,68,0]
# for digits in nums :
#     freq[digits]=freq.get(digits,0)+1
# for key,target_values in freq.items():
#     if 
#     print(key,target_values)

# class Alok :
#     def move(self):
#         print("Move")
#     def stop(self):
#         print("Stop")
#     def run(self):
#         print("Run")
# name=Alok()
# name.x=10
# name.y=20
# print(name.x)

"""[ ] Q5. Bank. A bank has accounts numbered 1 to n. 
Write Bank(balance), where balance is a list and balance[i] is the money in account i + 1. 
Add deposit(account, money), withdraw(account, money) and transfer(from_acc, to_acc, money). 
Each returns True if it worked, or False (changing nothing) if an account doesn’t exist or there isn’t enough money."""

# class Bank :
#     def __init__(self,balance):
#         self.balance=balance
#     def valid(self,account):
#         return 1<=account <=len(self.balance)
#     def deposit(self,account,money):
#         if not self.valid(account) :
#             return False
#         self.balance[account-1]+=money
#         return True
#     def withdraw(self,account,money):
#         if not self.valid(account):
#             return False
#         if money > self.balance[account-1] :
#             return False
#         self.balance[account-1]-=money
#         return True
#     def transfer(self,from_acc, to_acc, money):
#         if not self.valid(from_acc) or not self.valid(to_acc):
#             return False
#         if money > self.balance[from_acc-1] :
#             return False
#         self.balance[from_acc-1]-=money
#         self.balance[to_acc-1]+=money
#         return True
# b = Bank([10, 100, 20, 50, 30])
# print(b.withdraw(3, 10), b.transfer(5, 1, 20), b.deposit(5, 20))   # True True True
# print(b.transfer(3, 4, 15), b.withdraw(10, 50))                    # False False
# print(b.balance)                                                   # [30, 100, 10, 50, 30]

"""[ ] Q6. Stack that knows its minimum. 
Build MinStack with push(x), pop(), top() and get_min(). 
get_min() returns the smallest value in the stack and must be instant: no loop over the stack."""

# class MinStack :
#     def __init__(self):
#         self.stack=[]
#         self.mins=[]
#     def push(self,x):
#         self.stack.append(x)
#         if not self.mins or self.mins[-1] > x :
#             self.mins.append(x)
#         else :
#             self.mins.append(self.mins[-1])
#     def pop(self):
#         self.stack.pop()
#         self.mins.pop()
#     def top(self):
#         return self.stack[-1]
#     def get_min(self):
#         return self.mins[-1]
# ms = MinStack()
# ms.push(-2); ms.push(0); ms.push(-3)
# print(ms.get_min())           # -3
# ms.pop()
# print(ms.top(), ms.get_min()) # 0 -2

"""Q7. Browser history. 
Build BrowserHistory(homepage) with visit(url), back(steps) and forward(steps). 
visit opens a new page and wipes all forward history. 
back and forward move that many pages, never past the first or last page, and return the page you end up on."""


# class BrowserHistory :
#     def __init__(self,homepage):
#         self.pages=[homepage]
#         self.pos=0
#     def visit(self,url):
#         self.pages = self.pages[:self.pos + 1]
#         self.pages.append(url)
#         self.pos+=1
#     def back(self,steps):
#         self.pos-=steps
#         if self.pos < 0 :
#             self.pos = 0
#         return self.pages[self.pos]
#     def forward(self,steps):
#         self.pos+=steps
#         if self.pos > len(self.pages)-1 :
#             self.pos=len(self.pages) -1
#         return self.pages[self.pos]
# h = BrowserHistory("google.com")
# h.visit("youtube.com"); h.visit("github.com"); h.visit("python.org")
# print(h.back(1), h.back(1), h.forward(1))   # github.com youtube.com github.com
# h.visit("docs.python.org")
# print(h.forward(2), h.back(2), h.back(7))   # docs.python.org youtube.com google.com

"""[ ] Q8. Metro travel times. 
Build UndergroundSystem with check_in(card_id, station, t), check_out(card_id, station, t) and get_average_time(start, end). 
A passenger checks in at one station at time t and out later at another. 
get_average_time returns the average time of all finished trips from start to end."""

# class UndergroundSystem :
#     def __init__(self,t):
#         self.inside={}
#         self.trips={}
#     def check_in(self,card_id, station, t):
#         self.inside[card_id]=(station,t)
#     def check_out(self,card_id, station, t):
#         if card_id in self.inside:
#             self.trips=



