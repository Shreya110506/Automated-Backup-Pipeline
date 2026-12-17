
import subprocess
import sys
import logging
import os

# Create Logs folder if it doesn't exist
os.makedirs("Logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="Logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Backup pipeline started")

try:
    print("Starting Backup Pipeline...")

    logging.info("Starting backup")
    subprocess.run(
        [sys.executable, "backup.py"],
        check=True
    )
    logging.info("Backup completed")

    logging.info("Starting cleanup")
    subprocess.run(
        [sys.executable, "cleanup.py"],
        check=True
    )
    logging.info("Cleanup completed")

    print("Pipeline completed successfully!")
    logging.info("Pipeline completed successfully")

except subprocess.CalledProcessError as error:
    print("Pipeline failed!")
    logging.exception("Pipeline failed: %s", error)
