# AI-Based Code Generator with Detailed Code Explanation

A beginner-friendly Streamlit application that accepts a programming requirement in natural language and uses Google's Gemini API to generate source code and a structured explanation.

## Features
- Supports Python, Java, C, and C++.
- Generates a complete source-code block.
- Requests an algorithm, line-by-line explanation, programming concepts, sample input/output, and time/space complexity.
- Supports follow-up prompts to revise the existing solution.
- Downloads the generated explanation as a Markdown file.

## Requirements
- Python 3.10 or newer
- Visual Studio Code
- Internet connection
- Gemini API key

## Setup in VS Code (Windows PowerShell)

1. Extract this folder and open it in VS Code using **File > Open Folder**.
2. Open **Terminal > New Terminal**. Confirm the terminal is inside the `AI_Code_Generator` folder.
3. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

4. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this for the current terminal only, then activate again:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```

5. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. Get a Gemini API key from Google AI Studio: https://aistudio.google.com/app/apikey
7. In the app's left Settings panel, paste the key into **Gemini API key**. Alternatively, copy `.env.example` to `.env` and replace the placeholder with your key. Never share or upload `.env`.
8. Run the app:

   ```powershell
   python -m streamlit run app.py
   ```

9. Streamlit should open the app in your browser, usually at `http://localhost:8501`.
10. Enter a requirement, select Python/Java/C/C++, and click **Generate code**. To revise the result, enter a follow-up request under **Modify the code**.

## If a command does not work
- `py` not found: install Python from https://www.python.org/downloads/ and select **Add Python to PATH** during installation.
- `pip` not found: use `python -m pip install -r requirements.txt`.
- `streamlit` not found: ensure `.venv` is activated and install requirements again.
- Model not found / unavailable: change the Gemini model in the app's Settings to a model currently available to your API key. Model availability can vary by account and API version.
- 401 / invalid API key: create or paste a valid key.
- 429 / quota error or 503: check API quota and try again later.

## Security and limitations
- The app does not execute generated programs. It generates code and explanations for the user to review and run separately.
- Do not commit `.env` or share your API key.
- AI output can contain mistakes. Review and test generated code before relying on it.
- Gemini API use may be subject to Google's pricing, quotas, and terms.
