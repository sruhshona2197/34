
# 76. Custom Boolean
class Light:
    def __init__(self, state):
        self.state = state

    def __bool__(self):
        return self.state == "ON"

l = Light("ON")
print(bool(l))


# 77. Class Variable
class Employee:
    company = "Google"

e1 = Employee()
e2 = Employee()
print(e1.company, e2.company)


# 78. Destructor
class Demo:
    def __del__(self):
        print("Deleted")

d = Demo()


# 79. Hybrid Inheritance
class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

print(D.mro())

