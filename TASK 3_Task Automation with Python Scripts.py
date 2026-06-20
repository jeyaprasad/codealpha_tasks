import os
import shutil

def automate_jpg_mover(source_dir, destination_dir):
    print("--- Starting File Automation Task ---")
    
    # Verify if the source directory actually exists
    if not os.path.exists(source_dir):
        print(f"❌ Error: The source folder '{source_dir}' does not exist.")
        return

    # Check and create destination directory if it's missing
    if not os.path.exists(destination_dir):
        os.makedirs(destination_dir)
        print(f"📁 Created target destination folder: '{destination_dir}'")

    moved_count = 0

    # Scan the source directory
    for file_name in os.listdir(source_dir):
        # target lowercase and uppercase variations (like .JPG) safely
        if file_name.lower().endswith(".jpg"):
            source_file_path = os.path.join(source_dir, file_name)
            destination_file_path = os.path.join(destination_dir, file_name)
            
            # Move file execution
            shutil.move(source_file_path, destination_file_path)
            print(f"🚚 Moved: {file_name} -> {destination_dir}")
            moved_count += 1

    print(f"\n✅ Automation Complete! Total .jpg files moved: {moved_count}")

# Execution configuration example
if __name__ == "__main__":
    # Feel free to change these path strings to match your real local test folders!
    SOURCE_FOLDER = "./my_downloads"
    TARGET_FOLDER = "./organized_images"
    
    # Setup dummy folders quickly if executing directly for testing
    if not os.path.exists(SOURCE_FOLDER):
        os.makedirs(SOURCE_FOLDER)
        # Create a dummy file to prove the system works
        with open(os.path.join(SOURCE_FOLDER, "test_image.jpg"), "w") as f:
            f.write("dummy image data")
        print(f"🔧 Test Environment Setup: Created dummy folder '{SOURCE_FOLDER}' with one test .jpg file.")

    automate_jpg_mover(SOURCE_FOLDER, TARGET_FOLDER)