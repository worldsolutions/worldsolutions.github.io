from pathlib import Path

from flask import Flask, abort, send_from_directory

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

ALLOWED_EXTENSIONS = {
    ".html",
    ".css",
    ".js",
    ".png",
    ".gif",
    ".jpg",
    ".svg",
    ".ico",
}

@app.route("/")
def home():
    return send_from_directory(str(BASE_DIR), "index.html")

@app.route("/<path:filename>")
def static_files(filename):
    extension = Path(filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        abort(404)

    return send_from_directory(str(BASE_DIR), filename)