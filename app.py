from flask import Flask, request, jsonify
import secure_vault as vault

app = Flask(__name__)
vault_instance = vault.SecureDataVault()

@app.route('/api/register', methods=['POST'])
def web_register():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')
    capability = data.get('capability', 'LEVEL_1_USER')

    if not username or not password:
        return jsonify({"error": "Missing credentials"}), 400

    success = vault_instance.register_user(username, password, capability)
    if success:
        return jsonify({"message": f"User '{username}' registered successfully!"}), 201
    else:
        return jsonify({"error": "Username already exists"}), 400

@app.route('/api/login', methods=['POST'])
def web_login():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Missing credentials"}), 400

    capability_token = vault_instance.secure_login_pipeline(username, password)
    
    if capability_token:
        return jsonify({
            "status": "Authenticated",
            "message": "Double-Layer Protocol Clear!",
            "capability_token_loaded": capability_token
        }), 200
    else:
        return jsonify({"status": "Access Denied", "reason": "Security pipeline rejection"}), 401

if __name__ == '__main__':
    print("🚀 Starting ultra-lightweight cloud vault API server...")
    app.run(host='0.0.0.0', port=5000, debug=True)