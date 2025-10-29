filename = input("Enter file name: ")

try:
    with open(filename, 'r') as file:
        text = file.read()
        words = text.split()
        print(f"The file '{filename}' contains {len(words)} words.")
except FileNotFoundError:
    print("File not found! Please check the filename and try again.")