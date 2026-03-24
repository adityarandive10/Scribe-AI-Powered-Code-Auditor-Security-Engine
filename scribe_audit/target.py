import os

# TEST FILE: Contains intentional security vulnerabilities
def connect_to_database():
    # RISK 1: Hardcoded sensitive information
    api_key = "12345-SECRET-KEY-DO-NOT-SHARE"
    print(f"Connecting with key: {api_key}")

def search_files():
    # RISK 2: Insecure user input (Potential Shell Injection)
    folder_name = input("Enter folder to search: ")
    os.system(f"ls {folder_name}") 

def calculate_data(items):
    # RISK 3: Inefficient loop (Performance issue)
    result = []
    for i in range(len(items)):
        for j in range(len(items)):
            if items[i] == items[j]:
                result.append(items[i])
    return result

if __name__ == "__main__":
    connect_to_database()
    search_files()