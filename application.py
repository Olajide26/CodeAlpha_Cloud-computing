import sqlite3
import uuid
import threading
from flask import Flask, request, jsonify, render_template_string

# ======================================================
# 1. CORE ENGINE LAYER 
# ======================================================
class CloudBusSystem:
    def __init__(self, db_path="bus_live_storage.db"):
        self.db_path = db_path
        self.active_server_instances = 1
        self.max_traffic_per_server = 3
        self.lock = threading.Lock()
        self._initialize_database()

    def _initialize_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS routes (
                route_id TEXT PRIMARY KEY,
                destination TEXT NOT NULL,
                base_price REAL NOT NULL,
                available_seats INTEGER NOT NULL
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tickets (
                ticket_token TEXT PRIMARY KEY,
                username TEXT NOT NULL,
                route_id TEXT NOT NULL,
                price_paid REAL NOT NULL,
                status TEXT NOT NULL
            )
        ''')
        cursor.execute("SELECT COUNT(*) FROM routes")
        if cursor.fetchone()[0] == 0:
            cursor.executemany(
                "INSERT INTO routes VALUES (?, ?, ?, ?)",
                [("R101", "Lagos Central", 25.0, 5), ("R102", "Abuja Express", 75.0, 10)]
            )
            conn.commit()
        conn.close()

    def check_and_scale_infrastructure(self, current_simulated_traffic):
        with self.lock:
            needed_servers = (current_simulated_traffic // self.max_traffic_per_server) + 1
            if needed_servers > self.active_server_instances:
                print(f"⚠️ [CLOUD ALARM] Traffic Spike! Current Requests: {current_simulated_traffic}")
                print(f"🚀 Dynamically provisioning {needed_servers - self.active_server_instances} new virtual server instance(s)...")
                self.active_server_instances = needed_servers
                print(f"🟢 Scaling Complete. Active server infrastructure cluster count: {self.active_server_instances}\n")

    def book_ticket(self, username, route_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT destination, base_price, available_seats FROM routes WHERE route_id = ?", (route_id,))
            route = cursor.fetchone()
            if not route:
                return {"status": "Failed", "reason": "Invalid route identity"}
            destination, fixed_price, available_seats = route
            if available_seats <= 0:
                return {"status": "Failed", "reason": f"Sold Out! No seats remaining for {destination}"}
            unique_token = f"PASS-{uuid.uuid4().hex[:10].upper()}"
            cursor.execute("UPDATE routes SET available_seats = available_seats - 1 WHERE route_id = ?", (route_id,))
            cursor.execute(
                "INSERT INTO tickets (ticket_token, username, route_id, price_paid, status) VALUES (?, ?, ?, ?, ?)",
                (unique_token, username, route_id, fixed_price, "ACTIVE")
            )
            conn.commit()
            return {"status": "Success", "token": unique_token, "destination": destination, "price": fixed_price}
        except sqlite3.Error as e:
            conn.rollback()
            return {"status": "Failed", "reason": f"Database error: {e}"}
        finally:
            conn.close()

# ======================================================
# 2. FLASK WEB SERVER API LAYER
# ======================================================
app = Flask(__name__)
transit_engine = CloudBusSystem()
application = app

HTML_DASHBOARD = """
<!DOCTYPE html>
<html>
<head>
    <title>CloudBus Pass System</title>
    <style>
        body { font-family: sans-serif; margin: 40px; background: #f4f6f9; text-align: center; }
        .container { max-width: 500px; background: white; padding: 30px; border-radius: 8px; margin: auto; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
        h2 { color: #1a73e8; }
        button { background: #1a73e8; color: white; border: none; padding: 12px; width: 100%; border-radius: 4px; cursor: pointer; font-size: 16px; font-weight: bold; }
        button:hover { background: #155cb4; }
        input { width: 95%; padding: 10px; margin-bottom: 15px; border: 1px solid #ccc; border-radius: 4px; }
    </style>
</head>
<body>
    <div class="container">
        <h2>🚌 CloudBus Digital Pass Terminal</h2>
        <p>Book secure transit credentials instantaneously across our auto-scaled network infrastructure matrix.</p>
        <hr style="border:0; border-top:1px solid #eee; margin-bottom:20px;">
        <input type="text" id="username" placeholder="Enter Commuter Username"><br>
        <button onclick="purchasePass()">Issue Digital Secure Pass</button>
        <div id="result" style="margin-top:20px; font-size:16px; color:#137333;"></div>
    </div>
    <script>
        async function purchasePass() {
            const user = document.getElementById('username').value.trim();
            const res = document.getElementById('result');
            if(!user) return alert('Enter a username!');
            res.innerHTML = "Processing dynamic provisioning...";
            const response = await fetch('/api/book', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username: user, route_id: 'R101' })
            });
            const data = await response.json();
            if(response.status === 201) {
                res.style.color = "#137333";
                res.innerHTML = `✅ <b>Pass Issued!</b><br>Destination: ${data.destination}<br>Token: <code>${data.ticket_token}</code>`;
            } else {
                res.style.color = "#c5221f";
                res.innerHTML = `❌ Error: ${data.error}`;
            }
        }
    </script>
</body>
</html>
"""

@app.route('/')
def load_dashboard():
    return render_template_string(HTML_DASHBOARD)

@app.route('/api/book', methods=['POST'])
def handle_api_booking():
    payload = request.get_json() or {}
    username = payload.get('username')
    route_id = payload.get('route_id')

    if not username or not route_id:
        return jsonify({"error": "Missing parameters"}), 400

    booking_result = transit_engine.book_ticket(username, route_id)

    if booking_result["status"] == "Success":
        return jsonify({
            "message": "Secure reservation completed",
            "ticket_token": booking_result["token"],
            "destination": booking_result["destination"]
        }), 201
    else:
        return jsonify({"error": booking_result["reason"]}), 422

if __name__ == '__main__':
    print("🚀 Initiating AWS Cloud-Ready Bus System Web Endpoint Server...")
    application.run(host='0.0.0.0', port=8080, debug=True)
    