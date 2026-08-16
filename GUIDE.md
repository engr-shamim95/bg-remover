# Background Remover — Step-by-Step Guide

Three ways to remove image backgrounds: **CLI**, **Web App**, and **Desktop App**.

---

## 1. Setup

### Prerequisites
- Python 3.10+ installed
- pip (Python package manager)

### Install dependencies

Open a terminal in the project folder and run:

```bash
pip install -r requirements.txt
```

This installs:
- `rembg[cpu]` — AI background removal engine
- `flask` — Web server (for web mode)
- `Pillow` — Image processing
- `numpy` — Numerical operations

> **First run:** `rembg` will download a 176 MB AI model (`u2net.onnx`). This happens once and takes 1-2 minutes depending on your internet speed.

---

## 2. CLI Mode (Command Line)

Best for: batch processing, scripting, automation.

### Basic usage

```bash
python run.py cli input.jpg -o output.png
```

### Options

| Flag | Description |
|------|-------------|
| `-o, --output` | Output file path (default: `input_nobg.png`) |
| `--alpha-matting` | Better edge quality (slower) |
| `--bgcolor R,G,B,A` | Replace background with color e.g. `255,0,0,255` for red |

### Examples

```bash
# Simple remove
python run.py cli photo.jpg

# Custom output path
python run.py cli photo.jpg -o result.png

# Better edges + blue background
python run.py cli photo.jpg --alpha-matting --bgcolor 0,0,255,255

# Batch process all jpgs in a folder (PowerShell)
Get-ChildItem *.jpg | ForEach-Object {
    python run.py cli $_.Name -o "$($_.BaseName)_nobg.png"
}
```

---

## 3. Web App (Browser)

Best for: interactive use, drag-and-drop, one-off edits.

### Start the server

```bash
python run.py web
```

Or specify a custom host/port:

```bash
python run.py web --host=0.0.0.0 --port=8080 --debug
```

### How to use

1. Open your browser to **http://127.0.0.1:5000**
2. **Drag & drop** an image onto the upload zone, or click to browse
3. (Optional) Enable **Alpha matting** for better edge quality
4. (Optional) Pick a **background color**
5. Click **Remove Background**
6. Wait a few seconds — the result appears below
7. Click **Download** to save the PNG with transparency

### Screenshot flow

```
[Upload Zone] → [Preview] → [Options] → [Process] → [Download]
```

### Sharing on your network

To access from other devices on your LAN:

```bash
python run.py web --host=0.0.0.0
```

Then find your IP with `ipconfig` and visit `http://YOUR_IP:5000`.

---

## 4. Desktop App (GUI)

Best for: offline use, no browser needed, save-to-file workflow.

### Launch

```bash
python run.py desktop
```

### How to use

1. Click **Select Image** and pick a photo
2. The image appears in the preview area
3. (Optional) Check **Alpha matting** for better edges
4. (Optional) Click the color swatch to pick a background color
5. Click **Remove Background**
6. Wait for processing — the result replaces the preview
7. Click **Save Result** to export as PNG

### Keyboard shortcuts

| Action | Shortcut |
|--------|----------|
| Select image | Click button |
| Save result | Click button (enabled after processing) |

---

## 5. Tips & Troubleshooting

### Quality tips
- Use **alpha matting** for images with fine details (hair, fur) — it's slower but gives much better results
- The default U^2-Net model works well on people, pets, and products
- Results are always saved as **PNG with transparency** (RGBA)

### Common issues

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: No module named 'rembg'` | Run `pip install -r requirements.txt` |
| Model download is slow | The 176 MB model downloads once. Ensure stable internet. |
| "No onnxruntime backend" | Run `pip install "rembg[cpu]"` |
| Web app won't start on port 5000 | Use `--port=8080` to pick a different port |
| Desktop app won't open | Tkinter is included with Python. On some Linux systems install `python3-tk` |

### File size limits
- **Web app:** 32 MB max upload
- **CLI:** No limit
- **Desktop:** No limit

---

## 6. Under the Hood

- **Model:** [U^2-Net](https://github.com/xuebinqin/U-2-Net) — a deep neural network trained for salient object detection
- **Library:** [rembg](https://github.com/danielgatis/rembg) — Python wrapper for background removal
- **Engine:** ONNX Runtime (CPU) — runs the model efficiently on any machine

The model file is cached at `~/.u2net/u2net.onnx` after first download.
