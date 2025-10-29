import os

# Folder name with images
folder = "image"

try:
    # Change directory to the folder
    os.chdir(folder)
    
    count = 1
    for filename in os.listdir():
        if filename.lower().endswith(".jpg"):
            new_name = f"image{count}.jpg"
            os.rename(filename, new_name)
            print(f"Renamed: {filename} → {new_name}")
            count += 1

    print("\nAll .jpg files renamed successfully!")

except FileNotFoundError:
    print(f"Error: The folder '{folder}' was not found. Please check the folder name.")