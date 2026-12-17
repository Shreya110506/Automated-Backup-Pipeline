
import os
import time

# Define backup folder
backup_folder = "Backups"

# Retention period in days
retention_days = 7

# Convert days into seconds
retention_seconds = retention_days * 24 * 60 * 60

# Get current time
current_time = time.time()

# Check backup files
for filename in os.listdir(backup_folder):

    file_path = os.path.join(backup_folder, filename)

    # Process only ZIP files
    if filename.endswith(".zip") and os.path.isfile(file_path):

        # Get file creation time
        file_time = os.path.getmtime(file_path)

        # Calculate file age
        file_age = current_time - file_time

        # Delete old backups
        if file_age > retention_seconds:

            os.remove(file_path)

            print("Deleted old backup:", filename)

        else:
            print("Backup retained:", filename)

print("Cleanup completed successfully!")
