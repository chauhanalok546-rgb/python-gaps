"""[ ] Q1. Parking lot. A car park has a fixed number of spaces for big, medium and small cars.
Write ParkingSystem(big, medium, small) with add_car(car_type), where car_type is 1 (big), 2 (medium) or 3 (small).
If there is a free space of that type, the car parks there and the method returns True;
otherwise it returns False."""

# class ParkingSystem :
#     def __init__(self,big,medium,small):
#         self.big=big
#         self.medium=medium
#         self.small=small
#     def add_car(self,car_type):
#         if car_type ==1:
#             if self.big >0:
#                 self.big-=1
#                 return True
#         elif car_type ==2:
#                 if self.medium >0:
#                     self.medium-=1
#                     return True
#         elif car_type == 3:
#             if self.small > 0:
#                 self.small -= 1
#                 return True
#         return False
# p = ParkingSystem(1, 1, 0)
# print(p.add_car(1), p.add_car(2), p.add_car(3), p.add_car(1))   # True True False False

"""Your own set. Build MyHashSet with add(key), 
remove(key) and contains(key) for whole numbers, without using Python’s set or dict.
Adding a key twice keeps one copy; removing a missing key does nothing."""

# class MyHashSet:
#     def __init__(self):
#         self.items=[]
#     def add(self,key):
#         if key not in self.items:
#             self.items.append(key)
#     def remove(self,key):
#         if key in self.items:
#             self.items.remove(key)
#     def contains(self,key):
#         if key in self.items :
#             return True
#         return False
# s = MyHashSet()
# s.add(1); s.add(2); s.add(1001)
# print(s.contains(1), s.contains(3), s.contains(1001))   # True False True
# s.remove(1)
# print(s.contains(1))                                     # False

"""Q3. Recent calls. Write RecentCounter with ping(t), 
where t is a time in milliseconds and each call has a bigger t than the last. ping records the call 
and returns how many calls happened in the last 3000 ms, from t - 3000 to t, including this one."""

# class RecentCounter :
#     def __init__(self):
#         self.calls=[]
#     def ping(self,time):
#         self.calls.append(time)
#         while self.calls[0] < time - 3000 :
#             self.calls.pop[0]
#         return len(self.calls)

"""[ ] Q4. Your own dict. 
Build MyHashMap with put(key, value), get(key) and remove(key) for whole-number keys and values, without using dict.
get returns -1 if the key isn’t there. 
put on an existing key replaces its value."""

# class MyHashMap:           #using dict
#     def __init__(self):
#         self.data = {}
#     def put(self, key, value):
#         self.data[key] = value
#     def get(self, key):
#         return self.data.get(key, -1)
#     def remove(self, key):
#         if key in self.data:
#             self.data.pop(key)

# class ParkingSystem :
#     def __init__(self,big,medium,small):
#         self.big=big
#         self.medium=medium
#         self.small=small
#     def add_car(self,car_type):
#         if car_type==1 :
#             if self.big >0 :
#                 self.big-=1
#                 return True
#         elif car_type==2 :
#             if self.medium >0 :
#                 self.medium-=1
#                 return True
#         elif car_type==3 :
#             if self.small >0 :
#                 self.small-=1
#                 return True
#         return False
    
# p = ParkingSystem(1, 1, 0)
# print(p.add_car(1), p.add_car(2), p.add_car(3), p.add_car(1))   # True True False False

# class MyHashSet :
#     def __init__(self):
#         self.data=[]
#     def add(self,key):
#         if key not in self.data :
#             self.data.append(key)
#     def remove(self,key):
#         if key in self.data :
#             self.data.remove(key)
#     def contains(self,key):
#         if key in self.data :
#             return True 
#         else :
#             return False
# s = MyHashSet()
# s.add(1); s.add(2); s.add(1)
# print(s.contains(1), s.contains(3))   # True False
# s.remove(2); s.remove(99)
# print(s.contains(2))                  # False        

# class RecentCounter :
#     def __init__(self):
#         self.data=[]
#     def ping(self,t):
#         self.data.append(t)

#         while self.data[0] < t-3000 :
#             self.data.pop(0)
#         return len(self.data)
# r = RecentCounter()
# print(r.ping(1), r.ping(100), r.ping(3001), r.ping(3002))   # 1 2 3 3

# class MyHashMap :
#     def __init__(self):
#         self.data=[]
#     def put(self,key,value):
#         for pair in self.data :
#             if pair[0]==key :
#                 pair[1]=value
#                 return
#         self.data.append([key, value])
#     def get(self,key):
#         for pair in self.data:
#             if pair[0]==key:
#                 return pair[1]
#         return -1
#     def remove(self,key):
#         for pair in self.data :
#             if pair[0]==key :
#                 self.data.remove(pair)
# m = MyHashMap()
# m.put(1, 1); m.put(2, 2)
# print(m.get(1), m.get(3))   # 1 -1
# m.put(2, 1)
# print(m.get(2))             # 1
# m.remove(2)
# print(m.get(2))             # -1




#21 july 1969
#28 january 1979
#15 february 2002

# class ParkingSystem :
#     count=0
#     def __init__(self,big,medium,small):
#         self.big=big
#         self.medium=medium
#         self.small=small
#         ParkingSystem.count+=1
#     def __str__(self):
#         return f"big: {self.big}, medium: {self.medium}, small: {self.small}"
#     def add_car(self,car_type):
#         if car_type==1 :
#             if self.big >0 :
#                 self.big-=1
#                 return True
#         elif car_type==2 :
#             if self.medium >0 :
#                 self.medium-=1
#                 return True
#         elif car_type==3 :
#             if self.small >0 :
#                 self.small-=1
#                 return True
#         return False
# p1 = ParkingSystem(1, 1, 0)
# print(p1.add_car(1), p1.add_car(2), p1.add_car(3), p1.add_car(1))  # True True False False
# print(p1)                     # big: 0, medium: 0, small: 0
# p2 = ParkingSystem(2, 0, 5)
# p3 = ParkingSystem(0, 0, 1)  
# print(ParkingSystem.count)

"""A bank has accounts numbered 1 to n. 
Write Bank(balance), where balance is a list and balance[i] is the money in account i + 1. 
Add deposit(account, money), withdraw(account, money) and transfer(from_acc, to_acc, money). 
Each returns True if it worked, or False (changing nothing) if an account doesn’t exist or there isn’t enough money."""

class Bank :
    def __init__(self):
        self.data=[]
    def 