#Q9.Create a class Counter with a value starting at 0.
#Add methods to:
#increment
#decrement
#display value

class counter:
    def __init__(self,value):
        self.value = value
        print("Initial value:", self.value)

    def increment(self):
        self.value = self.value + 1
        print("After increment:", self.value)

    def decrement(self):
        self.value =  self.value - 1
        print("After decrement:", self.value)

    def display(self):
        print("Final value:", self.value)


c = counter(9)
c.increment()
c.decrement()

c.display()
