# 📂 dl-sorter

A lightweight, cross-platform Command-Line Interface (CLI) tool written in Python that monitors your download folders and automatically sorts incoming files into organized subdirectories based on their file extensions. 

Built using `watchdog` for real-time file system monitoring.

## ✨ Features

*   **Real-time Monitoring:** Uses OS-level file system events (via `watchdog`) to instantly detect and move files the moment they finish downloading.
*   **Browser-Safe:** Automatically ignores temporary browser files (`.crdownload`, `.part`, `.tmp`) so it doesn't try to move a file that is still downloading.
*   **Multi-Directory Support:** Watch multiple folders (e.g., `~/Downloads`, `~/Desktop`) simultaneously.
*   **Customizable Rules:** Easily add or change file sorting rules by editing a simple `config.json` file without touching the Python code.
*   **Cross-Platform:** Automatically detects the correct path to your Downloads folder whether you are on macOS, Windows, or Linux.

## 📁 Project Structure

```text
dl-sorter/
├── main.py           # The entry point and file watcher (Watchdog)
├── sort.py           # The core logic for moving files
├── config.json       # The dictionary mapping file extensions to folders
├── requirements.txt  # Python dependencies
└── README.md