import io
import os
from pathlib import Path
from flask import Flask, render_template, request, send_file, jsonify
from core import remove_bg_bytes

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 32 * 1024 * 1024

UPLOAD_DIR = Path("static/uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/remove", methods=["POST"])
def remove():
    if "image" not in request.files:
        return jsonify({"error": "No image provided"}), 400

    file = request.files["image"]
    if file.filename == "":
        return jsonify({"error": "No image selected"}), 400

    alpha_matting = request.form.get("alpha_matting") == "on"
    bgcolor_raw = request.form.get("bgcolor", "").strip()

    bgcolor = None
    if bgcolor_raw:
        try:
            r, g, b = int(bgcolor_raw[1:3], 16), int(bgcolor_raw[3:5], 16), int(bgcolor_raw[5:7], 16)
            bgcolor = (r, g, b, 255)
        except (ValueError, IndexError):
            pass

    input_bytes = file.read()
    result_bytes = remove_bg_bytes(
        input_bytes,
        alpha_matting=alpha_matting,
        bgcolor=bgcolor,
    )

    return send_file(
        io.BytesIO(result_bytes),
        mimetype="image/png",
        as_attachment=False,
        download_name=Path(file.filename).stem + "_nobg.png",
    )


def run(host="127.0.0.1", port=5050, debug=False):
    print(f"Web app running at http://{host}:{port}")
    app.run(host=host, port=port, debug=debug)


if __name__ == "__main__":
    run()
