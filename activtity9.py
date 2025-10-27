class student :
    grade = 11
    print("Hi, I am a student of grade", grade)
ob = student()

class fruit :
    def __init__(self, name, color):
        self.name = name
        self.color = color
    def intro(self):
        print("Hello, I am", self.name)
apple = fruit('Apple', 'Red')
apple.intro()

class student :
    grade = 11
    name = "Ayaan"
    def introduction(self):
        print("Hi, I am a student")
    def details(self):
        print("My name is", self.name)
        print("I study in grade", self.grade)
ob = student()
ob.introduction()
ob.details()

class parrot :
    species = "Bird"
    def __init__(self, name, age):
        self.name = name
        self.age = age
blu = parrot("Blu", 10)
woo = parrot("Woo", 15)
print("Blu is a {}".format(blu.species))
print("Woo is also a {}".format(woo.species))
print("{} is {} years old".format(blu.name, blu.age))
print("{} is {} years old".format(woo.name, woo.age))