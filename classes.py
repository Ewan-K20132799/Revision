

class Bird:

    def __init__(self,
                 name,
                 age):

        self.name = name
        self.age = age

    def chirp(self):
        print(f"{self.name} is now chirping.")

    def squark(self):
        print(f"{self.name} is squarking.")


my_bird = Bird('Rooster', 7)
your_bird = Bird('Charles', 13)

print(f"My bird's name is {my_bird.name}.")
print(f"My birds age is {my_bird.age}.")
my_bird.chirp()

print(f"\nYour birds name is {your_bird.name}")
print(f"\nYour birds age is {your_bird.age}")
your_bird.chirp()

my_bird.squark()
your_bird.squark()