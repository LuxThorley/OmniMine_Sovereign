#!/usr/bin/env python3
"""
zip_creator.py
Packages the OmniMine Sovereign Web project into a downloadable .zip
"""
import zipfile
import os

def create_zip():
    output = "OmniMine_Sovereign_Web.zip"
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk("."):
            for file in files:
                if file.endswith(".zip") or file == "zip_creator.py":
                    continue
                path = os.path.join(root, file)
                arcname = os.path.relpath(path, ".")
                z.write(path, arcname)
    print(f"Created {output}")

if __name__ == "__main__":
    create_zip()
