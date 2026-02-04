"""object-oriented programming is a technique in which the programs a re written on the bases of classes
and objects. its a more convinent way to organize,manage and understand code"""

"""A class is a template for creating objects.it defines characterstics that object will have."""
"""When a class is called it creates an object """
"""Function declared inside a class is called a method"""
"""A constructor is a special method that runs automatically when an object is created.
 it is used to initialize variables"""
"""self is used to connect variables and methods to objects"""
class Person:
    age = 16 # class variable 
    def __init__(self,name,age,field):
        self.name = name # instance variables (overrides class one)
        self.age = age
        self.field = field

    def intro(self):#method created 
        print(f"my name is {self.name},age is {self.age} and i am doing {self.field}")

        
    def intro(self):#this method will over ride the previous one  
        print(f"my name is {self.name},age is {Person.age} and i am doing {self.field}")
                                    #person.age is used to access class variable

s = Person("husnain",2,"ics") #object created
a = Person("asghar",6,"bio") #another object created
s.intro()
a.intro()
print(s.name)
print(a.field)



