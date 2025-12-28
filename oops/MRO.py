class A:
    label = "a:base class"

class b(A) :
    label = "B : masal"

class c(A):
    label = "c blens"

class d(c, b):
     pass

cup = d()
print(cup.label)
print(d.__mro__)

     