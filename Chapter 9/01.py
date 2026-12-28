# class Student:
     
#     name = "nitin"
#     roll = "40"

# s1 = Student()
# print(s1.name)
# s2 = Student()
# print(Student.roll)



class Student :
    def __init__  (self,fullname) :
        self.name = fullname
        print("constructor automat")

s1 = Student("nitu")        