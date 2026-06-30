# 🛡️ SecureCloud Vault: SQL Injection Prevention & Data Leak Detection

An ultra-lightweight, production-ready cloud API system built to secure sensitive user data against Advanced SQL Injection (SQLi) attacks and unauthorized data leaks. 

---

## 🚀 Core Architecture Features

This project satisfies all criteria for **Task 2: Detecting Data Leaks Using SQL Injection**:

*   **Dual-Layer Security Pipeline**: Separates execution blocks from query string parameters and utilizes dynamic validation filters.
*   **Application-Layer Encryption**: Employs 256-bit data obfuscation mapping keys to secure data packets prior to database insertion.
*   **Capability Code Authentication**: Restricts framework operations based on cryptographically verified privilege tokens (`CAP_LEVEL_2`).
*   **Micro-Infrastructure Footprint**: Engineered with Python, Flask, and SQLite3 for minimal resource consumption.

---

## 📁 System Component Mapping

The implementation layout consists of three primary code layers:

*   `secure_vault.py`: Core logic module managing cryptography functions, capability filters, and database drivers.
*   `test_vault.py`: Automated simulator executing programmatic tautology and credential escalation exploits.
*   `app.py`: Production REST API gateway routing input parameters safely over standard network interfaces.

---

## 🛠️ Installation & Setup

Follow these commands within your terminal environment to initialize the framework:

### 1. Environment Installation
```bash
pip install flask
```

### 2. Launching the Security API Server
```bash
python app.py
```
*The host interface will bind natively to `http://localhost:5000`.*

---

## 🧪 Verification & Attack Testing Suite

Open an independent parallel console instance to fire testing payloads across the local network boundary:

### Test Case A: Safe User Registration
Registers an identity signature record while generating system encryption matrices:
```bash
python -c "import urllib.request, json; data = json.dumps({'username': 'net_user', 'password': 'MySecurePassword789'}).encode(); req = urllib.request.Request('http://localhost:5000/api/register', data=data, headers={'Content-Type': 'application/json'}); print(urllib.request.urlopen(req).read().decode())"
```
**Expected Response:** `{"message": "User 'net_user' registered successfully!"}`

### Test Case B: SQL Injection Attack Block
Injects a classic bypass string payload (`net_user' OR '1'='1`) into the network request channel:
```bash
python -c "import urllib.request, json; data = json.dumps({'username': 'net_user\' OR \'1\'=\'1', 'password': 'WrongPassword'}).encode(); req = urllib.request.Request('http://localhost:5000/api/login', data=data, headers={'Content-Type': 'application/json'}); print(urllib.request.urlopen(req).read().decode())"
```
**Expected Response:** `HTTP Error 401: UNAUTHORIZED` *(The network interface drops the link instantly, protecting internal system assets from leaks).*

---

## 📊 Security Defense Specifications


| Defense Layer | Core Mitigation Target | Operational Strategy | Status |
| :--- | :--- | :--- | :--- |
| **Layer 1** | SQL Structural Manipulation | Strictly maps incoming parameters to literals using placeholder markers (`?`). | Active |
| **Layer 2** | Cryptographic Forgery | Validates server hashes to block credential-harvesting actions. | Active |
| **Auth Ring** | Data Leak/Escalation | Rejects mismatched runtime capabilities (`CAP_*`) if query permissions do not match. | Active |