# self keyword is mandatory for calling variable names into method
# instance and class variables have whole different purpose
# constructor name should be __init__
# new keyword in not required in Python when you create object


class Calculator:
    num = 100

    #default constructor
    def __init__(self,a,b):
        self.firstNumber = a
        self.secondNumber = b
        print("I am called automatically when object is created")

    def getData(self):
        print("I am now executing as a method in class")

    def Summation(self):
        return self.firstNumber + self.secondNumber + Calculator.num


# Create object of the class by coming completely outside the class
obj = Calculator(2,3) #syntax to create objects in Python
obj.getData()
print(obj.Summation())

obj1 = Calculator(6,7) #syntax to create objects in Python
obj1.getData()
print(obj1.Summation())
