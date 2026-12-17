
import os
import zipfile
from datetime import datetime

# Define source and backup folders
source_folder = "Source_Files"
backup_folder = "Backups"

# Get current date and time
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# Create backup filename
backup_name = f"backup_{timestamp}.zip"

# Complete backup path
backup_path = os.path.join(backup_folder, backup_name)

# Create ZIP backup
with zipfile.ZipFile(backup_path, "w", zipfile.ZIP_DEFLATED) as zipf:

    for root, dirs, files in os.walk(source_folder):

        for file in files:
            file_path = os.path.join(root, file)

            zipf.write(
                file_path,
                os.path.relpath(file_path, source_folder)
            )

print("Backup created successfully!")
print("Backup location:", backup_path)
