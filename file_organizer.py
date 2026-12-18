import os
import shutil
print("File Organizer Started!")
folder_path = "MyFiles"
print("Files found:", os.listdir(folder_path))
destination_folder = os.path.join(folder_path, "Organized_Images")
os.makedirs(destination_folder, exist_ok=True)
for filename in os.listdir(folder_path):
    if filename.lower().endswith((".jpg", ".jpeg", ".png")):
        print("Image found:", filename)
        shutil.move(
    os.path.join(folder_path, filename),
    os.path.join(destination_folder, filename)
)
        print("All JPG and JPEG images organized successfully!")
        print("All images organized successfully!")