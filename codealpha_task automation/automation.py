# Task 3: Task Automation with Python Scripts
# Goal: Move all .jpg files from a folder to a new folder
# Key Concepts: os, shutil, file handling

import os
import shutil


def move_jpg_files(source_folder, destination_folder):
    """Move all .jpg files from source_folder to destination_folder."""

    # Check if source folder exists
    if not os.path.exists(source_folder):
        print(f"  Error: Source folder '{source_folder}' does not exist.")
        return

    # Create destination folder if it doesn't exist
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)
        print(f"  Created destination folder: '{destination_folder}'")

    # Get all .jpg files from source folder
    jpg_files = [f for f in os.listdir(source_folder) if f.lower().endswith(".jpg")]

    if not jpg_files:
        print(f"  No .jpg files found in '{source_folder}'.")
        return

    print(f"\n  Found {len(jpg_files)} .jpg file(s). Moving...\n")

    moved = 0
    skipped = 0

    for filename in jpg_files:
        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)

        # Skip if file already exists in destination
        if os.path.exists(destination_path):
            print(f"  Skipped (already exists): {filename}")
            skipped += 1
        else:
            shutil.move(source_path, destination_path)
            print(f"  Moved: {filename}")
            moved += 1

    print(f"\n  Done! Moved: {moved} file(s), Skipped: {skipped} file(s).")


def run():
    """Main function to get folders from user and run the task."""
    print("=" * 50)
    print("     JPG FILE MOVER - Task Automation")
    print("=" * 50)

    source = input("\n  Enter source folder path: ").strip()
    destination = input("  Enter destination folder path: ").strip()

    move_jpg_files(source, destination)

    print("\n  Task complete!")


# Entry point
run()