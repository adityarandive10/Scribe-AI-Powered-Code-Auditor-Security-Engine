import os
from openai import OpenAI

# 1. Configuration
# Replace with your actual Groq API Key
GROQ_API_KEY = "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"

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

def get_audit_report(code_content):
    """Sends code to AI for security and quality analysis."""
    prompt = f"""
    You are a Senior Security Engineer. Analyze this Python code for:
    1. Security Risks (Hardcoded keys, SQL injection, insecure imports)
    2. Logic Flaws & Bugs
    3. Performance & Readability Improvements

    Return the report in this exact format:
    SCORE: x/100
    CRITICAL VULNERABILITIES: [List or None]
    SUGGESTED IMPROVEMENTS: [List]
    FINAL VERDICT: [One sentence]

    CODE TO AUDIT:
    {code_content}
    """
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def generate_fix(code_content):
    """Asks AI to rewrite the code to be secure and optimized."""
    prompt = f"Rewrite the following Python code to fix all security risks and optimize it. Return ONLY the code inside a triple backtick block:\n\n{code_content}"
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def run_audit():
    print("📜 --- SCRIBE: AI CODE AUDITOR & FIXER ---")
    file_path = input("\nEnter the path to the .py file you want to audit: ")

    if not os.path.exists(file_path):
        print("❌ Error: File not found at that path.")
        return

    try:
        with open(file_path, "r") as f:
            source_code = f.read()

        print(f"\n🔍 Analyzing {os.path.basename(file_path)}... Please wait.")
        report = get_audit_report(source_code)
        
        print("\n" + "="*50)
        print("🛡️  OFFICIAL AUDIT REPORT")
        print("="*50)
        print(report)
        print("="*50)

        # Feature: Automatic Fixing
        fix_choice = input("\nWould you like Scribe to generate a fixed version of this file? (y/n): ")
        if fix_choice.lower() == 'y':
            print("🛠️  Generating optimized code...")
            fixed_code = generate_fix(source_code)
            
            # Save the fixed version
            new_filename = f"fixed_{os.path.basename(file_path)}"
            with open(new_filename, "w") as f:
                f.write(fixed_code)
            print(f"✅ Success! Fixed version saved as: {new_filename}")

    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    run_audit()