# Background Remover - Master Index & Architecture

## 🎯 Project Overview
This project is a versatile Image Background Remover application. It provides three different interfaces (CLI, Web, Desktop) backed by a single core machine-learning logic using the `rembg` library.

## 🛠 Technology Stack
- **Language:** Python 3
- **Core ML Library:** `rembg` (Uses U-2-Net model for background removal)
- **Image Processing:** `Pillow` (PIL), `numpy`
- **Web Interface:** `Flask`
- **Desktop Interface:** `Tkinter` (with `threading` to prevent UI freezing)

## 🏗 Architecture Design
The architecture strictly follows the **Separation of Concerns** principle. The core business logic (background removal) is completely decoupled from the user interfaces (CLI, Web, Desktop).

### 1. Entry Point: `run.py`
This is the main dispatcher script. It takes arguments and routes the execution to the appropriate interface mode.
- Command: `python run.py [cli|web|desktop]`

### 2. Core Logic: `core.py`
The "brain" of the application. It contains the raw functions to process images.
- `remove_bg()`: Reads an image from a file path, removes the background, and saves it to an output path.
- `remove_bg_bytes()`: Takes image bytes directly, removes the background, and returns the processed bytes (useful for the web app to avoid disk I/O).

### 3. User Interfaces (Clients)
- **Web (`web.py`):** A Flask application running on port 5050. It accepts POST requests with image files, processes them entirely in-memory using `core.remove_bg_bytes`, and returns the processed image.
- **Desktop (`desktop.py`):** A Tkinter-based GUI. It allows users to browse files, pick background colors, and toggle alpha matting. Heavy processing is offloaded to a background thread (`threading.Thread`) so the UI remains responsive.
- **CLI (`cli.py`):** A command-line interface using `argparse`. It reads input paths, processes the image using `core.remove_bg`, and saves the output.

## 📁 File Structure Map
```text
/ (Project Root)
├── run.py                 # Main entry point (Dispatcher)
├── core.py                # Core background removal ML logic
├── cli.py                 # Command-line interface logic
├── web.py                 # Flask web application logic
├── desktop.py             # Tkinter desktop application logic
├── requirements.txt       # Python dependencies (rembg, flask, pillow, etc.)
├── static/                # Static assets for the web app (uploads, css, js)
├── templates/             # HTML templates for the web app (index.html)
├── GUIDE.md               # User guide / Documentation
├── HOW_TO_RUN_BN.md       # Bengali guide on how to run the project
└── error.md               # Error documentation/troubleshooting
```

## 🔄 Data Flow Example (Web App)
1. User uploads an image via the HTML form (`templates/index.html`).
2. `web.py` receives the file in memory as bytes.
3. `web.py` calls `core.remove_bg_bytes(input_bytes)`.
4. `core.py` uses `rembg` to process the bytes and returns the image with a transparent background.
5. `web.py` packages the returned bytes into a `send_file` response and sends it back to the user's browser.

## ⚠️ Notes for Future AI Agents
- **Modifying UI:** If you need to change how the app looks, edit `web.py` (and `templates/`) or `desktop.py`. Do NOT touch `core.py`.
- **Upgrading ML Model:** If you want to change the background removal algorithm or library, ONLY modify `core.py`. Ensure the function signatures remain the same so the interfaces don't break.
- **Dependencies:** The project currently uses `rembg[cpu]`. If GPU acceleration is required, update `requirements.txt` to `rembg[gpu]` and ensure CUDA is installed on the host machine.

## 🐛 Troubleshooting
### Socket Access Forbidden Error (Port 5000)
If you see this error: `An attempt was made to access a socket in a way forbidden by its access permissions`
- **Cause:** Windows (especially Windows 10/11) often reserves port 5000 for internal services (like Windows Control Center), or another app is using it.
- **Solution:** This has been resolved by changing the default Flask port to **5050** in `run.py` and `web.py`. You can also manually specify a different port using CLI args if needed: `python run.py web --port=8080`.
