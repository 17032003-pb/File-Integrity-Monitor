# Simple File Integrity Monitor (FIM)

### 🛡️ Project Overview
This tool is a practical application of the **CIA Triad (Integrity)** concepts from the CompTIA Security+ (SY0-701) curriculum. It creates a digital fingerprint (SHA-256 Hash) of a file to detect unauthorized changes.

### 🎯 Objective
In cybersecurity, ensuring that critical system files have not been altered by malware or attackers is crucial. This script automates the hashing process to verify file integrity.

### 🔧 Tech Stack
* **Language:** Python 3
* **Libraries:** `hashlib`, `os`
* **Algorithm:** SHA-256 (Secure Hash Algorithm 256-bit)

### 🚀 How to Use
1.  Clone the repository:
    ```bash
    git clone [https://github.com/17032003-pb/File-Integrity-Monitor.git](https://github.com/17032003-pb/File-Integrity-Monitor.git)
    ```
2.  Run the script:
    ```bash
    python integrity_check.py
    ```
3.  Enter the path of the file you want to scan.
4.  Save the generated hash. If the file is modified later, the hash will change completely.

### 📚 What I Learned
* How **Hashing** differs from Encryption (One-way function).
* Implementing **File Integrity Monitoring (FIM)** logic in code.
* Using Python to interact with the OS file system securely.
