# 🐍 Python Automation & Data Labs

A collection of modular Python applications focused on task automation, persistent file handling (`JSON` / `TXT`), text analysis, and desktop GUI development.

## 📂 Repository Structure

| Project | Folder | Key Technologies & Concepts |
| :--- | :--- | :--- |
| **Expense Tracker** | `controldegastos/` | `json`, `pathlib`, CRUD operations, input validation |
| **Contact Manager** | `agenda/` | `json`, `pathlib`, search & sorting, error handling |
| **Word & Text Analyzer** | `contador_palabras/` | File parsing (`TXT`), frequency dictionaries, stop-word filtering |
| **Password Generator** | `generador_de_contraseñas/` | `tkinter`, `ttk`, `secrets` (cryptographic randomness), strength meter |

---

## 🚀 Projects Overview

### 1. Expense Tracker (`controldegastos/`)
CLI application to record, categorize, and summarize personal expenses with persistent storage in local `JSON` files using safe relative paths (`pathlib`).

### 2. Contact Manager (`agenda/`)
Interactive command-line phonebook supporting full CRUD operations (Create, Read, Update, Delete), alphabetical sorting, and case-insensitive search.

### 3. Word & Text Analyzer (`contador_palabras/`)
Text-processing utility that reads `.txt` files, filters common stop words, calculates word frequencies, identifies the longest word, and counts vowels and consonants.

### 4. Password Generator (`generador_de_contraseñas/`)
Desktop GUI application built with `Tkinter` that generates cryptographically secure passwords (`secrets`), evaluates password strength dynamically with a color-coded progress bar, and copies results to the clipboard.

---

## 🛠️ Requirements & Execution

All projects use **Python 3.10+** standard libraries (`pathlib`, `json`, `secrets`, `tkinter`), so no external `pip` installations are required.

```bash
# Clone the repository
git clone https://github.com

# Navigate to any project folder and run the script
cd python-automation-data-labs/generador_de_contraseñas
python generador_contrasenas.py
```

