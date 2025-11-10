import os
import shutil
from pathlib import Path

# --- Configuration ---
# Define the directory you want to organize.
# IMPORTANT: Change this path to your actual Downloads directory or a test folder.
# Example: TARGET_DIR = Path("/Users/YourName/Downloads") # For macOS/Linux
# Example: TARGET_DIR = Path("C:\\Users\\YourName\\Downloads") # For Windows
TARGET_DIR = Path("./Unsorted_Files") # Default to a local folder for demonstration

# Define the mapping of file extensions to folder names
FILE_TYPE_MAPPING = {
    # Documents
    '.pdf': '1_Documents', '.docx': '1_Documents', '.txt': '1_Documents',
    '.xlsx': '1_Documents', '.pptx': '1_Documents', '.csv': '1_Documents',

    # Images
    '.jpg': '2_Images', '.jpeg': '2_Images', '.png': '2_Images',
    '.gif': '2_Images', '.webp': '2_Images', '.svg': '2_Images',

    # Videos
    '.mp4': '3_Media', '.mov': '3_Media', '.avi': '3_Media',
    '.mkv': '3_Media', '.webm': '3_Media',

    # Audio
    '.mp3': '3_Media', '.wav': '3_Media', '.flac': '3_Media',

    # Executables and Zips (Installers, Compressed)
    '.exe': '4_Programs', '.dmg': '4_Programs', '.zip': '4_Programs',
    '.rar': '4_Programs', '.7z': '4_Programs', '.tar.gz': '4_Programs',

    # Code and Scripts
    '.py': '5_Code', '.js': '5_Code', '.html': '5_Code',
    '.css': '5_Code', '.json': '5_Code', '.md': '5_Code',
}

def organize_files(directory_path):
    """
    Scans a directory and moves files into categorized subfolders based on their extension.

    Args:
        directory_path (Path): The path object representing the directory to clean up.
    """
    if not directory_path.exists():
        print(f"Error: Directory not found at {directory_path}")
        return

    print(f"Starting organization in: {directory_path.resolve()}")
    processed_count = 0
    skipped_count = 0

    # Iterate over every item (file or folder) in the target directory
    for item in directory_path.iterdir():
        # Skip directories and the script itself
        if item.is_dir() or item.name == 'file_organizer.py':
            continue

        # Get the file extension and convert it to lowercase
        # item.suffix returns the last extension (e.g., '.py')
        # We handle multi-part extensions like '.tar.gz' separately if needed,
        # but for simplicity, we focus on the last suffix.
        extension = item.suffix.lower()

        # Determine the target folder name
        target_folder_name = FILE_TYPE_MAPPING.get(extension)

        if target_folder_name:
            # Construct the full path for the target folder
            target_folder = directory_path / target_folder_name
            
            # Create the folder if it doesn't exist
            target_folder.mkdir(exist_ok=True)
            
            # Construct the destination path for the file
            destination_path = target_folder / item.name

            try:
                # Move the file from its current location to the new folder
                shutil.move(str(item), str(destination_path))
                print(f"  Moved: {item.name} -> {target_folder_name}/")
                processed_count += 1

            except shutil.Error as e:
                # This often happens if the file with the same name already exists in the destination
                print(f"  Error moving {item.name}: {e}. Skipping.")
                skipped_count += 1
            except Exception as e:
                # Catch any other unexpected errors
                print(f"  An unexpected error occurred with {item.name}: {e}. Skipping.")
                skipped_count += 1

        else:
            # If the extension is not in our mapping, skip it (e.g., .ini, .log files)
            print(f"  Skipped: {item.name} (Unknown extension: {extension})")
            skipped_count += 1

    print("\n--- Organization Complete ---")
    print(f"Total Files Moved: {processed_count}")
    print(f"Total Files Skipped: {skipped_count}")


if __name__ == "__main__":
    # If the default folder doesn't exist, create it and some dummy files for a quick test
    if not TARGET_DIR.exists():
        TARGET_DIR.mkdir()
        print(f"Created dummy folder: {TARGET_DIR}")
        print("Creating dummy files for testing...")
        
        # Create some mock files
        (TARGET_DIR / "project_report.pdf").touch()
        (TARGET_DIR / "vacation_photo.jpg").touch()
        (TARGET_DIR / "meeting_notes.txt").touch()
        (TARGET_DIR / "installer.exe").touch()
        (TARGET_DIR / "my_script.py").touch()
        (TARGET_DIR / "unknown_file.log").touch()
        
        print("Test files created.")
        
    organize_files(TARGET_DIR)