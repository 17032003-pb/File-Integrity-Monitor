import hashlib
import os

def calculate_file_hash(filepath):
    """Calculates the SHA-256 hash of a file."""
    sha256_hash = hashlib.sha256()
    
    try:
        with open(filepath, "rb") as f:
            # Read the file in chunks to avoid using too much memory
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except FileNotFoundError:
        return None
    except OSError:
        return None

def main():
    print("--- Simple File Integrity Checker ---")
    file_path = input("Enter the path of the file to check: ").strip()
    
    # Remove quotes if user dragged and dropped file path
    if file_path.startswith('"') and file_path.endswith('"'):
        file_path = file_path[1:-1]

    file_hash = calculate_file_hash(file_path)
    
    if file_hash:
        print(f"\n[SUCCESS] File Found.")
        print(f"SHA-256 Hash: {file_hash}")
        print("\nCopy this hash and save it. If the file changes, this hash will change.")
    else:
        print("\n[ERROR] File not found. Please check the path.")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")