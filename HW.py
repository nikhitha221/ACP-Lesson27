class Dog():
    sound = "bark"

    def __init__(self, species, colour):
        self.species = species
        self.colour = colour

dog1 = Dog("Cocker Spaniel", "Black")
dog2 = Dog("Labrador", "Brown")

print("The sound that dog 1 makes is", dog1.sound)
print("The sound that dog 2 makes is", dog2.sound)
print("The species of dog 1 is called {}".format(dog1.species))
print("The species of dog 2 is called {}".format(dog2.species))
print("The colour of dog 1 is {}".format(dog1.colour))
print("The colour of dog 2 is {}".format(dog2.colour))