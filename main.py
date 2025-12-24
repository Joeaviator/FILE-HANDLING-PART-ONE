# File Handling Operations in Python

# 1. Open the file and print the entire contents
file = open("sample.txt", "r")
content = file.read()
print("Full File Content:\n")
print(content)
file.close()

print("\n-----------------------------\n")

# 2. Print the first ten characters of the file
file = open("sample.txt", "r")
print("First 10 characters:\n")
print(file.read(10))
file.close()

print("\n-----------------------------\n")

# 3. Print the first line of the file
file = open("sample.txt", "r")
print("First line of the file:\n")
print(file.readline())
file.close()

print("\n-----------------------------\n")

# 4. Print the first four lines of the file
file = open("sample.txt", "r")
print("First four lines of the file:\n")
for i in range(4):
    print(file.readline(), end="")
file.close()

print("\n\n-----------------------------\n")

# 5. Loop through the file and print all lines one by one
file = open("sample.txt", "r")
print("All lines in the file:\n")
for line in file:
    print(line, end="")
file.close()
