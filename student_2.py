class Student:
    def __init__(self, name, house, patronus):             
        self.name = name                         
        self.house = house
        self.patronus = patronus
    def __str__(self):                           
        return f"{self.name} from {self.house}"  
    @classmethod
    def get_student(cls):
        name = input("Name: ")
        house = input("House: ")
        return cls(name, house)    # instantiate a student object like using "Student."  

    # there is also @staticmethod
    # I can design classes in a hierarchical fashion: inheritance
    # a class inherits methods, variables from another
def main():
    student = Student.get()
    print(student)                               



if __name__ == "__main__":
    main()