import os
import zipfile
from pathlib import Path

# Define the folder and zip file name
installer_folder = Path.home() / "Downloads" / "trappus_installer"
output_zip = installer_folder / "trappus_installer_package.zip"

# Create list of files and folders to include in the zip package
files_to_include = [
    "requirements.txt",
    "function_app.py",
    "config.json",
    "README.md",
    "trappus_manifest.yaml"
]

# Create dummy files if they don't exist
for filename in files_to_include:
    file_path = installer_folder / filename
    if not file_path.exists():
        with open(file_path, 'w') as f:
            f.write(f"# This is {filename}\n")
        print(f"✔ Created missing file: {filename}")

# Zip the files
with zipfile.ZipFile(output_zip, 'w') as zipf:
    for filename in files_to_include:
        file_path = installer_folder / filename
        zipf.write(file_path, arcname=filename)

print(f"\n✅ Installer packaged successfully!")
print(f"📦 Output: {output_zip}")
print(f"\nNext: Upload this zip file into your Azure Function App or share with your team.")
