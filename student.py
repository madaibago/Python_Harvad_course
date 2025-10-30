# Creating our own data type: classes, a custom blueprint, a mold
# Class version 1
# class Student:
#     ...                     # enough to create it, if you don't want to standardize
#                             # This also creates a function identical to the class name

class Student:
    # init method to initialize the contents of an object of a class
    # Manifestation of OOP 
    def __init__(self, name, house, patronus):             # self gives access to object just created
        if not name:
            # sys.exit("Missing name")           # extreme solution
            raise ValueError ("Missing name")    # raise a custom exception to alert the programmer
        # These two lines verify how user initialize house variable, but they do not prevent that the
        # variable is reset later. For that use @property and @house.setter decorators
        # if house not in ["Griff", "Huff", "Rav", "Sly"]:
        #     raise ValueError("Invalid house")
        self.name = name                         # adding instance variables to objects
        self.house = house
        self.patronus = patronus
        # this function is called when we did "Student(name, house)"
    def __str__(self):                           # string representation of objects in this class
        return f"{self.name} from {self.house}"  # this appears if print(student)
    def charm(self):
        match self.patronus:
            case "Stag":
                return "🐴"
            case "Otter":
                return "🦦"
            case "terrier":
                return "🐶"
            case _:
                return "🪄"
    # the instance variable house is defined as a property to add a setter function that prevents undesired
    # changes of the variable
    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, name):
        if not name:
            raise ValueError ("Missing name")    # raise a custom exception to alert the programmer
        self._name = name
    
    @property
    def house(self):
        return self._house
    
    @house.setter
    def house(self,house):
        if house not in ["Griff", "Huff", "Rav", "Sly"]:
            raise ValueError("Invalid house")
        self._house = house

def main():
    student = get_student()
    # print(f'{student[0]} from {student[1]}')
    # print(f'{student["name"]} from {student["house"]}')
    # print(f'{student.name} from {student.house}')
    # student.house = "tra"
    print(student)                               # by default print memory address
    # print(student.charm())

# First solution, using several functions
# def get_name():
#     return input("Name: ")

# def get_house():
#     return input("House: ")

# Second solution, one function returning a touple
# def get_student():
#     name = input("Name: ")
#     house = input("House: ")
#     return name, house     # returning a tuple, an immutable object
#     # return (name, house) # alternative, more explicit
#                            #  good if this data is not to be changed

# Third solution, one function returning a Dict or an object of a class
def get_student():
    # student = {}           # Dicts are mutable
    # student["name"] = input("Name: ")
    # student["house"] = input("House: ") 
    # return student
    # name = input("Name: ")
    # house = input("House: ")
    # return {"name":name,"house":house}

    # student = Student()               # create an object with the class mold, instantiation of the class
    # student.name  = input("Name: ")   # attribute, instance variable inside of an object
    # student.house = input("House: ")

    name = input("Name: ")
    house = input("House: ")
    patronus = input("Patronus: ")
    return Student(name, house, patronus)      # a constructor call: constructs/instantiate a Student object

if __name__ == "__main__":
    main()