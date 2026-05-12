from flask import Flask, request, send_file
import subprocess
import tempfile

app = Flask(__name__)

@app.route("/capture", methods=["POST"])
def capture():
    data = request.json or {}
    x = data.get("x", 0)
    y = data.get("y", 0)
    width = data.get("width", 0)
    height = data.get("height", 0)

    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
        tmp_path = f.name

    cmd = ["screencapture", "-x"]
    if width and height:
        cmd.extend(["-R", f"{x},{y},{width},{height}"])
    cmd.append(tmp_path)

    subprocess.run(cmd, check=True)
    return send_file(tmp_path, mimetype="image/png")

if __name__ == "__main__":
    app.run(port=8080)
