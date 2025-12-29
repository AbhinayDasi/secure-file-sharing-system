from flask import Flask, render_template, request, send_file
from Crypto.Cipher import AES
import os

ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5 MB

UPLOAD_FOLDER = "uploads/encrypted"
DECRYPT_FOLDER = "decrypted"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(DECRYPT_FOLDER, exist_ok=True)

def load_key():
    return open("secret.key", "rb").read()

@app.route("/", methods=["GET", "POST"])
def upload_file():
    if request.method == "POST":
        file = request.files["file"]
        if file and allowed_file(file.filename):

            data = file.read()

            key = load_key()
            cipher = AES.new(key, AES.MODE_EAX)
            ciphertext, tag = cipher.encrypt_and_digest(data)

            encrypted_path = os.path.join(UPLOAD_FOLDER, file.filename)

            with open(encrypted_path, "wb") as f:
                f.write(cipher.nonce)
                f.write(tag)
                f.write(ciphertext)

            return render_template("download.html", filename=file.filename)

    return render_template("upload.html")

@app.route("/download/<filename>")
def download_file(filename):
    key = load_key()
    encrypted_path = os.path.join(UPLOAD_FOLDER, filename)

    with open(encrypted_path, "rb") as f:
        nonce = f.read(16)
        tag = f.read(16)
        ciphertext = f.read()

    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
    decrypted_data = cipher.decrypt_and_verify(ciphertext, tag)

    decrypted_path = os.path.join(DECRYPT_FOLDER, filename)

    with open(decrypted_path, "wb") as f:
        f.write(decrypted_data)

    response = send_file(decrypted_path, as_attachment=True)

    # 🔐 SECURITY CLEANUP
    os.remove(decrypted_path)

    return response


if __name__ == "__main__":
    app.run(debug=True)
