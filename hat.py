import random

class Hat:
    # class variable, which is different from an instance object
    # it is available in general through the class
    houses=["Griff", "Huff", "Rav", "Sly"]

    @classmethod                # this means, it can be called without instanciatng an object
    def sort(cls, name):
            print(name, "is in", random.choice(cls.houses))

Hat.sort("Harry")
