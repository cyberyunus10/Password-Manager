# 🔐 Secure CLI Password Manager

A secure, terminal-based password manager written in Python.  
Uses **PBKDF2 + Fernet symmetric encryption** to safely store credentials.

> Developed by **CyberYunus**

---

## 🚀 Features

- 🔑 Master password protection
- 🔐 Strong key derivation (PBKDF2-HMAC-SHA256)
- 🗄️ Encrypted local vault storage
- ➕ Add passwords
- 👁️ View saved passwords
- ❌ Delete passwords
- 🎨 Colored CLI interface

---

## 🛠️ Technologies Used

- Python 3
- cryptography (Fernet)
- PBKDF2HMAC
- colorama







## ⚙️ Installation

```bash
git clone https://github.com/cyberyunus10/Password-Manager.git
cd Password-Manager
pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python3 password_manager.py
```

First run will ask you to create a **master password**.

---

## 🖼️ Screenshots

![](screenshots/1.png)
![](screenshots/2.png)
![](screenshots/3.png)
![](screenshots/4.png)
![](screenshots/5.png)
![](screenshots/6.png)
![](screenshots/7.png)


---

## 🔒 Security Notes

- Master password is **never stored in plaintext**
- Uses **200,000 PBKDF2 iterations**
- Vault is encrypted using **Fernet symmetric encryption**

---

## 📌 Disclaimer

This project is for **educational purposes**.  
Not recommended for production use without further hardening.

---

## 👨‍💻 Author

**CyberYunus**  
Computer Engineering Student | Cyber Security Enthusiast
