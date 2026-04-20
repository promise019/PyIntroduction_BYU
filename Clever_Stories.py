# A story about a family going to the pet store...
# it generates a humorous family story set in Nigeria.
# It personalizes the experience by including family roles and a specific location and also using python methods to change the string cases (.Upper and .capitalize)

print("Please provide the following words to create your story:\n")

name = input("Input your brother's name: ")
location = input("Where do yo reside>? e.g cross river: ")
animal = input("choose an animal: ")
pet_name = input("What is your pet's name?: ")
parent = input("Enter your parent title (e.g Dad or mom):")
parent_name = input("parent's name: ")
exclamation = input("Enter an exclamation: ")
gender = input("choose a gender: ")

#This gives my user the idea that the maching is processing the data given to create a story
print("\nProcessing your story...")
print("-------------------")

story = f"My brother {name.capitalize()} and I went to a local pet store with {parent_name.capitalize()} not too far from my place in {location.capitalize()}. On reaching, we were ushered in by a {gender} nurse. We got into the {animal}'s room to choose from it, after the vet opened the door, my {parent} rushed in and unknowingly stepped on a {animal} and it gave a loud bark. My {parent} who was shocked shouted, {exclamation.upper()}!. We later bought the {animal} and named it after my {parent}"


print(story)