# Lesson 4: Remove items from a list
# use remove() to remove an item by its value. 
fruits = ["Apple", "Banana", "Orange"]
fruits.remove("Banana")
print(fruits)

# Challenge 4
# Create a list of five toys. 
# Remove one toy using remove(). 
# remove another toy using pop(). 
# Print the remaining toys. 
# Create a list of five toys
toys = ["Teddy Bear", "Doll", "plushie", "Squishie", "Stuffed Animal"]

# Remove one toy using remove()
toys.remove("Squishie")  # Removes by value

# Remove another toy using pop()
toys.pop(2)  # Removes by index (Teddy Bear is now at index 2 after removal)

# Print the remaining toys
print("Remaining toys:", toys)

# Lesson 5: Count and check list items
# Use len() to count the number of items. 
# Use in to check whether an item exists. 
fruits = ["Apple", "Banana", "Orange"]
print(len(fruits))
if "Apple" in fruits:
    print("Apple is in the list")
else:
    print("Apple is not in the list!")

# Challenge 5
# Create a list of five favourite games. 
# Count the games. 
# Ask the user to enter a game name. 
# Check whether the game exists in the list. 
# Display an appropriate message. 

# lesson 6: Loop through a list
# A for loop allows us to display every item in a list. 
fruit = ["Apple", "Banana", "Orange"]
for fruit in fruit:
    print(fruit)

# Challenge 6
# Create a list of five school subjects. 
# Use a for loop to print each subject with its number. 
    
# Use a for loop to print each subject with its number
# enumerate() gives both index and value; start=1 makes numbering start at 1
for number, subject in enumerate(subjects, start=1):
    print(f"{number}. {subject}")

    # Lesson 7: Sort and update a list
    # use sort() to arrange items alphabetically. 
    # Use an index to change an existing item. 
    fruits = ["Orange", "Apple", "Banana"]
    fruits.sort()
    print(fruits)
    fruits[0] = "Grapes"
    print(fruits)
