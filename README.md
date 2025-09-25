# ShadowCrypt 🔐

> *"In shadows, secrets stay safe"*

A lightweight personal encryption utility for securing your sensitive files.

## Features

- 🔒 AES-256 encryption via Fernet
- 🔑 PBKDF2 key derivation (480,000 iterations)
- 📁 Simple file encryption/decryption
- ☁️ Cloud backup support (premium)
- 🗑️ Secure file deletion

## Installation

```bash
git clone https://github.com/n1ghtw4tch3r_404/shadow-crypt.git
cd shadow-crypt
pip install -r requirements.txt
```

## Usage

```bash
# Encrypt a file
python shadow_crypt.py encrypt secret.txt mypassword

# Decrypt a file
python shadow_crypt.py decrypt secret.txt.enc mypassword
```

## Configuration

Copy `config.example.py` to `config.py` and configure your settings:

```bash
cp config.example.py config.py
```

## API Key

For premium features, get your API key at [shadowcrypt.io/api](https://shadowcrypt.io/api)

Set it as an environment variable:
```bash
export SHADOWCRYPT_API_KEY="your-key-here"
```

## Security Notice

⚠️ Never commit sensitive credentials to version control!

## License

MIT License - See LICENSE file

## Author

**n1ghtw4tch3r_404**  
*Security enthusiast | Night owl | Code in the shadows*

---

*"The best encryption is the one nobody knows exists."*
