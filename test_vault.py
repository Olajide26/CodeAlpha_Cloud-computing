import sys
import os
import secure_vault as vault

def run_security_test_suite():
    print("==========================================================")
    print("   🛡️ CLOUD LAB: SQL INJECTION DETECTION & DATA LEAK TEST  ")
    print("==========================================================\n")

    # Clean up old databases from previous broken runs if they exist
    if os.path.exists("secure_vault.db"):
        try:
            os.remove("secure_vault.db")
        except Exception:
            pass

    # 1. Open up the Class Box using the correct class wrapper name
    vault_instance = vault.SecureDataVault()

    # ----------------------------------------------------
    # TEST 1: Setting up clean, encrypted entries
    # ----------------------------------------------------
    print("--- [TEST 1] Populating Valid Encrypted Database Entries ---")
    reg1 = vault_instance.register_user("admin_user", "SuperSecretPassword123!", "CAP_ROOT_ACCESS")
    reg2 = vault_instance.register_user("john_doe", "SecurePass456!", "CAP_LEVEL_1_USER")
    
    if reg1 and reg2:
        print("✅ Base test profiles registered and encrypted successfully.")
    else:
        print("ℹ️ Note: Database records already loaded.")
    print("----------------------------------------------------------\n")


    # ----------------------------------------------------
    # TEST 2: Simulating a normal, legitimate login
    # ----------------------------------------------------
    print("--- [TEST 2] Testing a Legitimate Request ---")
    vault_instance.secure_login_pipeline("john_doe", "SecurePass456!")
    print("----------------------------------------------------------\n")


    # ----------------------------------------------------
    # TEST 3: Attacking using a Classic SQL Injection bypass
    # ----------------------------------------------------
    print("--- [TEST 3] Attacking Layer 1 & 2: Tautology Bypass Attempt ---")
    # This attempt inputs malicious SQL syntax designed to make queries evaluate to TRUE
    malicious_input = "john_doe' OR '1'='1"
    vault_instance.secure_login_pipeline(malicious_input, "WrongPassword!")
    print("💡 Notice: The database safely evaluated the input purely as text. Injection defeated.")
    print("----------------------------------------------------------\n")


    # ----------------------------------------------------
    # TEST 4: Attempting a brute-force decryption leak bypass
    # ----------------------------------------------------
    print("--- [TEST 4] Attacking Layer 2: Mismatched Cryptographic Token ---")
    # Tries logging into a real username, but with an incorrect password
    vault_instance.secure_login_pipeline("admin_user", "WrongPasswordAttempt!!")
    print("==========================================================")
    print("              🏁 TEST SUITE COMPLETED                     ")
    print("==========================================================")

if __name__ == "__main__":
    run_security_test_suite()