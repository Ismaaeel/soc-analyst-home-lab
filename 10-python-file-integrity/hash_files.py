import hashlib
from pathlib import Path


def hash_file(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while True:
                chunk = file.read(4096)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except OSError as error:
        print(f"Could not read {file_path}: {error}")
        return None


test_folder = Path("test_folder")

if not test_folder.is_dir():
    print("Error: Test folder does not exist.")

else:
    for file_path in sorted(test_folder.iterdir()):
        if file_path.is_file():
            file_hash = hash_file(file_path)

            if file_hash:
                print(f"{file_path.name}: {file_hash}")