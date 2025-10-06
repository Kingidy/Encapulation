# Class creation
class myClass:

    __privateVar = 27

    def __privMeth(self):
        print("I'm inside class myClass")

    
    def hello(self):
        print("Private Variable value: ", myClass.__privateVar)


# Object creation and method call
foo = myClass()
foo.hello()
foo.__privMeth
