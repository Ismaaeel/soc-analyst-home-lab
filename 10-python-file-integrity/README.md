# Python File Integrity Monitoring

## Project Overview

A beginner cybersecurity project that uses Python to calculate SHA-256 hashes and detect file changes.

## Legal and Ethical Considerations

This tool is designed only to monitor files in my own test folder or folders I have explicit permission to monitor.

Scanning or attacking systems without ownership or written permission is not permitted.

## Objective

Understand cryptographic hashing and how SHA-256 can help identify changes to files.

## Features

- Calculates SHA-256 hashes for files.
- Reads files in 4096-byte chunks.
- Displays each filename and its SHA-256 hash.
- Demonstrates how changing file contents changes the hash.
- Handles missing or unreadable files safely.
- Checks whether the test folder exists.

## Technologies Used

- Python 3
- hashlib
- pathlib

## How to Run

Run the following command from the project directory:

```bash
python3 hash_files.py
```

## Testing

- Created five sample text files.
- Ran the script twice and confirmed unchanged files produced identical hashes.
- Changed one character in file1.txt and confirmed its SHA-256 hash changed.
- Tested a missing file and confirmed the script displayed an error message without crashing.
