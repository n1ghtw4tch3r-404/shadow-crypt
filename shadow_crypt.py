#!/usr/bin/env python3
"""
ShadowCrypt - Personal Encryption Utility
Author: n1ghtw4tch3r_404
Version: 1.2.0

A simple encryption tool for securing personal files.
"""

import os
import sys
import hashlib
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

class ShadowCrypt:
    def __init__(self):
        self.salt = b'shadowcrypt_salt_v1'
        self.api_key = os.environ.get('SHADOWCRYPT_API_KEY')
        
    def derive_key(self, password: str) -> bytes:
        """Derive encryption key from password using PBKDF2"""
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=self.salt,
            iterations=480000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
        return key
    
    def encrypt_file(self, filepath: str, password: str) -> bool:
        """Encrypt a file with the given password"""
        try:
            key = self.derive_key(password)
            fernet = Fernet(key)
            
            with open(filepath, 'rb') as f:
                data = f.read()
            
            encrypted = fernet.encrypt(data)
            
            with open(filepath + '.enc', 'wb') as f:
                f.write(encrypted)
            
            print(f"[+] Encrypted: {filepath}.enc")
            return True
        except Exception as e:
            print(f"[-] Encryption failed: {e}")
            return False
    
    def decrypt_file(self, filepath: str, password: str) -> bool:
        """Decrypt a file with the given password"""
        try:
            key = self.derive_key(password)
            fernet = Fernet(key)
            
            with open(filepath, 'rb') as f:
                encrypted = f.read()
            
            decrypted = fernet.decrypt(encrypted)
            
            output_path = filepath.replace('.enc', '.dec')
            with open(output_path, 'wb') as f:
                f.write(decrypted)
            
            print(f"[+] Decrypted: {output_path}")
            return True
        except Exception as e:
            print(f"[-] Decryption failed: {e}")
            return False


def main():
    if len(sys.argv) < 4:
        print("Usage: shadow_crypt.py <encrypt|decrypt> <file> <password>")
        print("\nShadowCrypt v1.0.0 - Personal Encryption Utility")
        sys.exit(1)
    
    action = sys.argv[1].lower()
    filepath = sys.argv[2]
    password = sys.argv[3]
    
    crypt = ShadowCrypt()
    
    if action == 'encrypt':
        crypt.encrypt_file(filepath, password)
    elif action == 'decrypt':
        crypt.decrypt_file(filepath, password)
    else:
        print(f"[-] Unknown action: {action}")
        sys.exit(1)


if __name__ == "__main__":
    main()
