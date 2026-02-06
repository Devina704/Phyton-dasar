class Person:
    def __init__(mysillyobject, name, age):
        mysillyobject.name = name
        mysillyobject.age = age
        
    def myfunc(abc):
        print("hello my name is " + abc.name)
        
p1 = Person("Jhon", 36)
p1.myfunc()