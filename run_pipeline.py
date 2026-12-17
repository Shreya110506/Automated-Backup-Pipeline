
import subprocess
import sys

print("\n===== AUTOMATED BACKUP PIPELINE =====")

try:
    # Step 1: Create backup
    print("\nStep 1: Starting Backup...")
    subprocess.run([sys.executable, "backup.py"], check=True)

    # Step 2: Cleanup old backups
    print("\nStep 2: Starting Cleanup...")
    subprocess.run([sys.executable, "cleanup.py"], check=True)

    print("\n===== PIPELINE COMPLETED SUCCESSFULLY =====")

except subprocess.CalledProcessError:
    print("\nPipeline failed! Please check the error.")
