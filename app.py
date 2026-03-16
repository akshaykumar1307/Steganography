from flask import Flask, render_template, request, send_file, jsonify
import os
from stegno import encode_image, decode_image
from tts import text_to_speech

app = Flask(__name__)

UPLOAD = "uploads"
AUDIO = "static/audio"

os.makedirs(UPLOAD, exist_ok=True)
os.makedirs(AUDIO, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

# ---------- ENCODE & DOWNLOAD ----------
@app.route("/encode", methods=["POST"])
def encode():
    image = request.files['image']
    text = request.form['text']

    input_path = os.path.join(UPLOAD, image.filename)
    image.save(input_path)

    output_path = os.path.join(UPLOAD, "encoded.png")
    encode_image(input_path, text, output_path)

    return send_file(output_path, as_attachment=True)

# ---------- DECODE ----------
@app.route("/decode", methods=["POST"])
def decode():
    image = request.files['image']
    path = os.path.join(UPLOAD, image.filename)
    image.save(path)

    secret = decode_image(path)

    audio_path = os.path.join(AUDIO, "output.mp3")
    text_to_speech(secret, audio_path)

    return jsonify({
        "text": secret,
        "audio": audio_path
    })

if __name__ == "__main__":
    app.run(debug=True)
