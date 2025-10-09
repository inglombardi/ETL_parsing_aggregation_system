#!/usr/bin/env python3
import subprocess
import logging
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def display_tree():
    """Display the directory tree of the current project."""
    logging.info("Displaying project structure...")

    try:
        # Run the 'tree' command and capture output
        result = subprocess.run(["tree"], capture_output=True, text=True, check=True)
        print(result.stdout)
        logging.info("Project structure displayed successfully.")

    except FileNotFoundError:
        logging.error("The 'tree' command is not installed on this system.")
        logging.info("You can install it with one of the following commands:")
        if sys.platform.startswith("linux"):
            print("  sudo apt install tree")
        elif sys.platform == "darwin":
            print("  brew install tree")
        elif sys.platform == "win32":
            print("  choco install tree  (if using Chocolatey)")
        else:
            print("Please install 'tree' manually for your operating system.")

    except subprocess.CalledProcessError as e:
        logging.error(f"Error while executing 'tree': {e}")

if __name__ == "__main__":
    display_tree()
