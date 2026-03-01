# live-speech-chatbot-gemini
Live speech AI assistant chatbot using GEMINI LIVE API

This repository contains the code for a simple live‑speech chatbot that leverages the
**GEMINI LIVE API**. It's designed as a starting point; the `main.py` file is currently
empty and should be populated with your own logic.

---

## 🚀 Getting Started

These instructions will help you set up the project on a **Windows** machine.  The
steps are similar on macOS/Linux but the activation commands differ.

### ✅ Prerequisites

* Python 3.10 or newer (download from [python.org](https://python.org)).
* Git (optional, for cloning the repo).
* An API key for the GEMINI LIVE service (store it in an environment variable
  `GEMINI_API_KEY` or in a config file as you prefer).

### 🛠️ Create a virtual environment

```powershell
# run from the repository root
python -m venv myenv
```

> You may already have the `myenv` folder in place; if so you can skip re-creating it.

### 🔌 Activate the virtual environment

PowerShell (default on Windows):

```powershell
# a one‑time session change that does _not_ persist after you close PowerShell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\myenv\Scripts\Activate.ps1
```

If you'd like a permanent policy for the current user (requires no admin rights):
```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
.\myenv\Scripts\Activate.ps1
```

Alternatively, use the **Command Prompt** (cmd.exe):

```cmd
myenv\Scripts\activate.bat
```

Linux/macOS:

```bash
source myenv/bin/activate
```

> *Note:* In PowerShell, if you see `running scripts is disabled` you can use the
> first command above. It only affects the current shell.

### 📦 Install dependencies

Currently there are no external dependencies listed, but you can install
packages as needed. For example:

```bash
pip install requests sounddevice
```

When you have dependencies, create a `requirements.txt` file by running:

```bash
pip freeze > requirements.txt
```
```

### ▶️ Running the application

You can run your Python script directly:

```bash
python main.py
```

or, to use the **Streamlit** frontend described below, run:

```bash
streamlit run main.py
```

Replace `main.py` with your own entry point as you add functionality.  The
directory structure is intentionally minimal so you can expand it freely.

### 📁 Project Structure

```
LICENSE
README.md      ← you are here
main.py         ← application entry point (currently empty)
myenv/          ← Python virtual environment (ignored by version control)
```

### 💡 Tips

* Always activate the virtual environment before installing packages or running
  the code to keep dependencies isolated.
* Use `python -m pip` instead of `pip` if you have multiple Python versions.
* Add `myenv/` to `.gitignore` if you haven't already.

---

## 🖥️ Streamlit Frontend

A simple chat interface is included in `main.py` that can be launched with
Streamlit.  It shows past messages and sends user input to the GEMINI LIVE API
using the `GEMINI_API_KEY` environment variable.

To use it:

1. Make sure `streamlit` and `requests` are installed (`pip install -r requirements.txt`)
2. Set your API key in the environment or in `.streamlit/secrets.toml`:
   ```toml
   GEMINI_API_KEY = "your_key_here"
   ```
3. Start the server:
   ```bash
   streamlit run main.py
   ```

You can open the provided URL in a browser and chat with the bot.

---

---

Feel free to fork, extend and adapt this project for your own speech‑chatbot
experiments! Contributions are welcome via issues or pull requests.
