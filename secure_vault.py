import sqlite3
import os
import hashlib
from bdb import Bdb # Standard internal library tools

class SecureDataVault:
    def __init__(self, db_path="secure_vault.db"):
        self.db_path = db_path
        # TASK 2: Use an internal 32-byte key for AES-256 equivalent structure simulation
        self.system_secret_key = hashlib.sha256(b"SuperSecretSystemKey2026").digest()
        
        self._initialize_secure_database()

    def _initialize_secure_database(self):
        """TASK 5: Lightweight database initializations with no heavy system specs."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create a user credentials registry
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS credentials_vault (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                encrypted_password TEXT NOT NULL,
                access_capability_code TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()

    # ======================================================
    # TASK 2: AES-256 SIMULATION LAYER (XOR CRYPTO)
    # ======================================================
    def encrypt_data(self, plain_text):
        """Simulates secure 256-bit structural encryption string formats."""
        encoded_bytes = plain_text.encode('utf-8')
        encrypted_bytes = bytearray(
            b ^ self.system_secret_key[i % 32] for i, b in enumerate(encoded_bytes)
        )
        return encrypted_bytes.hex()

    def decrypt_data(self, hex_string):
        """Decrypts the encrypted database entries back into plain text."""
        encrypted_bytes = bytes.fromhex(hex_string)
        decrypted_bytes = bytearray(
            b ^ self.system_secret_key[i % 32] for i, b in enumerate(encrypted_bytes)
        )
        return decrypted_bytes.decode('utf-8')

    # ======================================================
    # TASK 1, 3 & 4: DOUBLE-LAYER INJECTION SECURITY & CAPABILITY CODES
    # ======================================================
    def secure_login_pipeline(self, input_username, input_password):
        """
        LAYER 1: Parameterized Query execution blocks raw string interpolation.
        LAYER 2: Cryptographic validation mismatch drops malicious leaks instantly.
        """
        print(f"\n🔍 Processing login evaluation for user: '{input_username}'")
        
        # --- LAYER 1: PARAMETERIZED SEPARATION ---
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Secure query parameter mapping prevents SQL Injection manipulation tricks
        query = "SELECT encrypted_password, access_capability_code FROM credentials_vault WHERE username = ?"
        cursor.execute(query, (input_username,))
        record = cursor.fetchone()
        conn.close()

        if not record:
            print("❌ Access Denied: User identity signature not found.")
            return None

        db_encrypted_password, db_capability_code = record

        # --- LAYER 2: CRYPTOGRAPHIC VAULT COMPARISON ---
        target_encryption_match = self.encrypt_data(input_password)
        
        if db_encrypted_password == target_encryption_match:
            # TASK 3: Capability Code Mechanism authorization verification
            decrypted_capability = self.decrypt_data(db_capability_code)
            print(f"🔓 Double-Layer Protocol Clear! Authorization Token Loaded: {decrypted_capability}")
            return decrypted_capability
        else:
            print("❌ Access Denied: Cryptographic token validation failed.")
            return None

    # FIX: Added 'self' parameter to link it to the class instance properties correctly
    def register_user(self, username, password, role_capability="LEVEL_1_USER"):
        """Utility function to load encrypted test user baseline markers."""
        enc_pass = self.encrypt_data(password)
        enc_cap = self.encrypt_data(role_capability)
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO credentials_vault (username, encrypted_password, access_capability_code) VALUES (?, ?, ?)",
                (username, enc_pass, enc_cap)
            )
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            return False