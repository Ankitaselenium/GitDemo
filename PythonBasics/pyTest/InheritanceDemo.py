from OOPsDemo import Calculator


class InheritanceDemo(Calculator): #Syntax to inherit property from parent class Calculator to child class
    num2 = 200

    def __init__(self):
        Calculator.__init__(self,2 , 10)

    def getCompleteData(self):
        return self.num2 + self.num + self.Summation()

#to call any method we need to create object
obj = InheritanceDemo()
print(obj.getCompleteData())
 