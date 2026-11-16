# Cipher App

A simple text encryption and decryption web application built with Python and Flask.

## Features

- Encrypt and decrypt text.
- Supports five cipher algorithms.
- Simple web interface.

## Supported Ciphers

- **Caesar Cipher** – Shifts letters by a fixed number of positions.
- **Atbash Cipher** – Replaces each letter with its opposite in the alphabet.
- **ROT13** – Shifts letters 13 positions.
- **Vigenère Cipher** – Uses a keyword to shift letters.
- **Rail Fence Cipher** – Rearranges letters in a zigzag pattern.

## Technologies

- Python
- Flask
- HTML
- CSS

## Run Locally

Clone the repository:

```bash
git clone https://github.com/Izmirku/Cipher_app.git
cd Cipher_app
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m ciphers.app
```

Open `http://127.0.0.1:5000` in your browser.

## License

No license specified yet.
