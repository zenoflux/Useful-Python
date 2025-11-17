###Automate sorting your messy directories###


import os
import shutil
from datetime import datetime, timedelta
from pathlib import Path



#User input to select directory to organize
source_folder = os.path.expanduser(input("Enter the directory you wish to organize: "))

# Define destination folders and their corresponding file extensions
destination_folders = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".rtf", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Installers": [".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm"]
}

# Create a log of operations
log_file = os.path.join(source_folder, "sort_log.txt")
with open(log_file, "w") as log:
    log.write(f"File sorting started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

    # Process each file in the source folder
    for file in os.listdir(source_folder):
        file_path = os.path.join(source_folder, file)

        # Skip folders and the log file itself
        if os.path.isfile(file_path) and file != "sort_log.txt":
            file_moved = False

            # Check file against each category
            for folder, extensions in destination_folders.items():
                if any(file.lower().endswith(ext) for ext in extensions):
                    # Create destination folder if it doesn't exist
                    dest_folder = os.path.join(source_folder, folder)
                    os.makedirs(dest_folder, exist_ok=True)

                    # Move the file
                    dest_path = os.path.join(dest_folder, file)
                    shutil.move(file_path, dest_path)

                    log.write(f"Moved: {file} to {folder}\n")

                    file_moved = True
                    break

            if not file_moved:
                # Handle uncategorized files
                misc_folder = os.path.join(source_folder, "Miscellaneous")
                os.makedirs(misc_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(misc_folder, file))
                log.write(f"Moved: {file} to Miscellaneous\n")

    log.write(f"\nFile sorting completed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    print("Clean up complete. Have a nice day!")
