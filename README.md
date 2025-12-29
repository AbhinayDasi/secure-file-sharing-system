# 🔐 Secure File Sharing System

## 📌 Overview
A Flask-based secure file sharing application that encrypts files using AES before storage and decrypts them securely during download.

## 🏗 Architecture
- Flask backend
- AES encryption (EAX mode)
- Encrypted file storage
- Secure key handling

## 🔒 Security Features
- AES encryption at rest
- Integrity verification
- Key stored outside source code
- Decrypted file auto-cleanup
- File size & type validation

## ▶ How to Run
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python generate_key.py
python app.py
