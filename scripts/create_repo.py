# scripts/create_repo.py
import os
import sys
import requests
import subprocess

# Import Data file
from structure_config import STRUCTURES

#  create_folder_structure functions

def create_folder_structure(base_dir, infra_tool):
    print(f"Creating complete empty folder structure for {infra_tool}...")
    os.makedirs(base_dir, exist_ok=True)

    # Tool Structure
    config = STRUCTURES.get(infra_tool)
    if not config:
        print(f"❌ Error: No structure defined for {infra_tool}")
        sys.exit(1)

    folders = config["folders"]
    files = config["files"]

    # Create Folders 
    for folder in folders:
        os.makedirs(os.path.join(base_dir, folder), exist_ok=True)

    # Create Empty Files 
    for file in files:
        file_path = os.path.join(base_dir, file)
        
        if os.path.dirname(file_path):
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
        open(file_path, 'w').close()
        
    print(f"Folder structure for {infra_tool} created successfully!")
