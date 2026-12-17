from http import HTTPStatus
from flask import Flask, jsonify, render_template, request
import json

import baseconversion

from pathlib import Path

import sys

if getattr(sys, "frozen", False):
    # PyInstaller executable
    
    BASE_DIR = Path(sys.executable).resolve().parent
    RESOURCE_DIR = Path(sys._MEIPASS)
else:
    # Running from Python source
    
    BASE_DIR = Path(__file__).resolve().parent
    RESOURCE_DIR = BASE_DIR

app = Flask(__name__, template_folder=str(RESOURCE_DIR / "templates"),)

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/api/test")
def test():
    return jsonify(baseconversion.test())

@app.get("/api/get_constants")
def get_constants():
    return jsonify(baseconversion.get_constants())

@app.get("/api/convert_to_base")
def convert_to_base():
    value = request.args["value"]
    base = request.args.get("base",type=int)
    
    if base is None or base < 2:
        return {"error": "Base must be an integer >= 2."}, HTTPStatus.BAD_REQUEST
    
    return jsonify(baseconversion.convert_to_base(value, base))

@app.get("/api/convert_to_multiple_bases")
def convert_to_multiple_bases():
    value = request.args["value"]
    start_base = request.args.get("start_base",type=int)
    end_base = request.args.get("end_base",type=int)
    
    results = [{"base": base, "number": baseconversion.convert_to_base(value, base)} for base in range(start_base, end_base + 1)]
    return jsonify(results)

if __name__ == "__main__":
    print("base converter")
    print("Running at http://localhost:5010/")
    app.run(debug=False, port=5010)

    



