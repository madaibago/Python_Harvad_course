class Wizard:                                       # 3- Create superclass to avoid redundancy
    def __init__(self, name):
        if not name:
            raise ValueError ("Missing name")    
        self.name = name

class Student(Wizard):                              # 2- Students inherits from the superclass Wizard
    def __init__(self,name,house):
        # if not name:
        #     raise ValueError ("Missing name")    
        # self.name = name
        super().__init__(name)                      # Reference to superclass init method
        self.house = house

class Professor:
    def __init__(self, name, subject):
        # if not name:    
        #     raise ValueError ("Missing name")       # 1- code repeated in Student, it could be improved
        # self.name = name
        self.subject = subject


wizard = Wizard("Albus")                            # not a student or a prof.
student = Student("Harry", "Griff")
professor = Professor("Severus", "Defense")