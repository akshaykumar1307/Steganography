from flask import Flask, render_template, request
from PIL import Image
from steganography import encode, decode, convert_to_grayscale
from gtts import gTTS
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
STATIC_FOLDER = "static"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/encode", methods=["POST"])
def encode_image():
    image_file = request.files["image"]
    message = request.form["message"]

    image = Image.open(image_file)
    gray = convert_to_grayscale(image)
    encoded_img = encode(gray, message)

    path = os.path.join(STATIC_FOLDER, "encoded.png")
    encoded_img.save(path)

    return render_template("index.html", encoded=True)

@app.route("/decode")
def decode_page():
    return render_template("decode.html")

@app.route("/decode_image", methods=["POST"])
def decode_image():
    image_file = request.files["image"]
    image = Image.open(image_file)

    secret = decode(image)

    tts = gTTS(secret)
    audio_path = os.path.join(STATIC_FOLDER, "audio.mp3")
    tts.save(audio_path)

    return render_template("decode.html", message=secret, audio=True)

if __name__ == "__main__":
    app.run(debug=True)
