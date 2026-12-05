import backend
import random
stren = random.randint(8, 17)
intel = random.randint(8, 17)
wis = random.randint(8, 17)
dext = random.randint(8, 17)
constit = random.randint(8, 17)
charis = random.randint(8, 17)
print("Welcome to the D&D Character Creator!")
print("Let's get started on your character.")
print("To start with, your morality is " + str(backend.backend_morals_axis()) +
       " " + str(backend.backend_morals()) + ".")
print("And your race? Well, that should be obvious, no? " + str(backend.backend_race()) + ".")
print (backend.backend_stats(stren, intel, wis, dext, constit, charis))
print("With these stats, fate has clearly intended you to be a " + backend.backend_class(stren, intel, wis, dext) + ".")
print("Your level is " + str(random.randint(1, 10)) + ".")
print(input("Press Enter to close..."))