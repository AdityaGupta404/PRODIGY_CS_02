# 🔐 Pixel Manipulation Image Encryption Tool (PRODIGY_CS_02)

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![CustomTkinter](https://img.shields.io/badge/GUI-CustomTkinter-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-orange?style=for-the-badge)

A modern desktop application built using **Python** and **CustomTkinter** that performs **image encryption and decryption** using deterministic **pixel manipulation**. The project provides a clean graphical interface, side-by-side image preview, and key-based reversible encryption.

---

## 📌 Project Overview

This project was developed as **Task 02** of the **Prodigy InfoTech Cyber Security Internship**.

Instead of using traditional cryptographic algorithms like AES, this project demonstrates the concept of **image security through pixel manipulation**. The image is encrypted by rearranging pixel positions based on a user-provided numeric key. Using the same key restores the original image perfectly.

---

# ✨ Features

- 🔐 Key-Based Image Encryption
- 🔓 Reversible Image Decryption
- 🖼️ Live Side-by-Side Image Preview
- ⚡ Fast Image Processing
- 🎨 Modern CustomTkinter GUI
- 📂 Easy Image Selection
- 💾 Save Encrypted & Decrypted Images
- 🖥️ Cross Platform Support

---

# 🖼️ Application Preview

> **(Screenshots will be added soon.)**

```
assets/
│
├── home.png
├── encrypted.png
└── decrypted.png
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/AdityaGupta404/PRODIGY_CS_02.git

cd PRODIGY_CS_02
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Application

```bash
python image_encryptor.py
```

---

# 📂 Project Structure

```
PRODIGY_CS_02
│
├── assets/
├── encrypted/
├── decrypted/
├── image_encryptor.py
├── utils.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

# 🔄 Encryption Workflow

```
Original Image
       │
       ▼
Read Pixel Data
       │
       ▼
Generate Numeric Key
       │
       ▼
Shuffle Pixel Positions
       │
       ▼
Encrypted Image
       │
       ▼
Enter Same Secret Key
       │
       ▼
Restore Original Image
```

---

# 📦 Requirements

- Python 3.10+
- CustomTkinter
- Pillow
- NumPy

Install everything with:

```bash
pip install -r requirements.txt
```

---

# 🚀 Future Improvements

- AES-256 Encryption Support
- Drag & Drop Image Upload
- Password Strength Indicator
- Multiple Image Encryption
- Encryption History
- Dark / Light Theme Switch
- Image Metadata Protection

---

# 👨‍💻 Author

**Aditya Gupta**

Second Year B.Tech CSE (AI & ML)

Inderprastha Engineering College (IPEC)

Cyber Security Enthusiast

Python Developer

GitHub:
https://github.com/AdityaGupta404

---

# 📄 License

This project is licensed under the MIT License.

---

## ⭐ If you found this project useful, don't forget to star the repository.