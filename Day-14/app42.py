class A:
    data = []
    def add(self,x): self.data.append(x)

class B(A):pass

a,b = A(), B()
a.add(10)
a.add(20)

print(A.data, B.data)
