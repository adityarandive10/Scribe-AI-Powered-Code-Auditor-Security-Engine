# 📜 Scribe: AI-Powered Code Auditor & Security Engine

**Scribe** is a high-performance command-line tool designed for **Static Application Security Testing (SAST)**. Developed as a final-year project, it acts as an automated "Senior Security Engineer," utilizing Large Language Models (LLMs) to analyze Python source code for vulnerabilities, logic errors, and performance bottlenecks.

---

## 🚀 Key Features

* **Security Auditing:** Automatically detects critical risks like **SQL Injection**, **Shell Injection**, and **Hardcoded API Keys**.
* **Performance Optimization:** Identifies inefficient logic (e.g., $O(N^2)$ loops) and suggests algorithmic improvements.
* **Automated Remediation:** Generates a fully refactored and modernized version of the source code.
* **Quantitative Scoring:** Assigns a **Security Health Score (0-100)** to measure code integrity.
* **Project Modernizer:** Can mirror and "deep-clean" entire project directories while preserving non-Python assets (HTML/CSS/JS).

---

## 🛠️ Technical Architecture

* **Language:** Python 3.10+
* **AI Intelligence:** Llama-3.3-70b-versatile (via Groq Cloud API)
* **UI Framework:** `rich` (for tables, progress bars, and syntax highlighting)
* **File Handling:** `pathlib` and `shutil` for robust directory management.

---

## 📦 Installation & Setup

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/yourusername/scribe-ai-auditor.git](https://github.com/yourusername/scribe-ai-auditor.git)
    cd scribe-ai-auditor
    ```

2.  **Install Dependencies:**
    ```bash
    pip install openai rich
    ```

3.  **Configure API Key:**
    Replace the `GROQ_API_KEY` in `scribe.py` with your personal key from the [Groq Console](https://console.groq.com/).

---

## 🖥️ Usage

Run the auditor from your terminal:

```bash
python scribe.py