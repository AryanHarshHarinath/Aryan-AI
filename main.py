# Read old memory
with open("memory.txt", "r") as file:
    memory = file.read()

print("I remember:")
print(memory)

# Learn new memory
new_memory = input("\nTell me something new: ")

with open("memory.txt", "w") as file:
    file.write(new_memory)

print("Memory updated successfully!")