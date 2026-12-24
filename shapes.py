class A:
    def hello(self): return "A hello"
    def bye(self): return "A bye"
class B(A):
    def hello(self): return "B hello"
print(B().hello(), B().bye())          # Q1

class P:
    def __init__(self): self.x = 1
class C(P):
    def __init__(self): self.y = 2
c = C()
print(c.y, hasattr(c, "x"))            # Q2

class C2(P):
    def __init__(self):
        super().__init__()
        self.y = 2
c2 = C2()
print(c2.x, c2.y)                      # Q3

class D(A):
    def hello(self): return super().hello() + " + D"
print(D().hello())                     # Q4
print(isinstance(D(), A), isinstance(A(), D))   # Q5

from collections import Counter, defaultdict
print(Counter("banana").most_common(1))         # Q6
d = defaultdict(list)
d["a"].append(1)
print(d["a"], d["z"], len(d))   