import os
import shutil

# Configuration
# For testing, we use a local 'downloads_test' folder. 
# In real usage, this would be: os.path.expanduser("~/Downloads")
TARGET_DIR = "downloads_test" 

EXTENSIONS = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Executables": [".exe", ".msi", ".bat", ".sh"]
}

def organize_files():
    if not os.path.exists(TARGET_DIR):
        os.makedirs(TARGET_DIR)
        print(f"Created test directory: {TARGET_DIR}")
        print("Please put some files in there to test.")
        return

    for filename in os.listdir(TARGET_DIR):
        file_path = os.path.join(TARGET_DIR, filename)

        if os.path.isfile(file_path):
            extension = os.path.splitext(filename)[1].lower()
            
            moved = False
            for folder_name, exts in EXTENSIONS.items():
                if extension in exts:
                    move_file(file_path, folder_name, filename)
                    moved = True
                    break
            
            if not moved:
                move_file(file_path, "Others", filename)

def move_file(file_path, folder_name, filename):
    folder_path = os.path.join(TARGET_DIR, folder_name)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    
    new_path = os.path.join(folder_path, filename)
    shutil.move(file_path, new_path)
    print(f"Moved: {filename} -> {folder_name}/")

if __name__ == "__main__":
    print(f"Organizing files in: {TARGET_DIR}")
    organize_files()
    print("Done!")
