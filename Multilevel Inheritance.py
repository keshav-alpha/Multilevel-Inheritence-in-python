#(Multilevel Inheritance)
class Grandfather:
    def show(self):
        print("Grandfather")
class Father(Grandfather):
    def show(self):
        print("Father")
class Son(Father):
    def show(self):
        print("Son")   
s=Son()
s.show()

#(Multiple Inheritence)
class Teacher:
    def show(self):
        print("I am a Teacher")
class Student:
    def show(self):
        print("I am a Student")
class TeachingAssistant(Teacher, Student):
    def show(self):
        print("I am a Teaching Assistant")
ta = TeachingAssistant()
ta.show()

