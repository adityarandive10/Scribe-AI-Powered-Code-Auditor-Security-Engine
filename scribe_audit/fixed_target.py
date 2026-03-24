```python
import os
import getpass
import hashlib
import subprocess

# Secure way to store API keys
def get_api_key():
    # Use environment variables to store sensitive information
    return os.environ.get('API_KEY')

def connect_to_database():
    # RISK 1: Hardcoded sensitive information (Fixed)
    api_key = get_api_key()
    print(f"Connecting with key: {hashlib.sha256(api_key.encode()).hexdigest()}")

def search_files():
    # RISK 2: Insecure user input (Potential Shell Injection) (Fixed)
    folder_name = input("Enter folder to search: ")
    # Use subprocess instead of os.system for security
    subprocess.run(['ls', folder_name]) 

def calculate_data(items):
    # RISK 3: Inefficient loop (Performance issue) (Fixed)
    seen = set()
    result = set()
    for item in items:
        if item in seen:
            result.add(item)
        seen.add(item)
    return list(result)

if __name__ == "__main__":
    connect_to_database()
    search_files()
```