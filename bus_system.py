import sqlite3
import uuid
import threading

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
        cursor.execute("CREATE TABLE IF NOT EXISTS routes (route_id TEXT PRIMARY KEY, destination TEXT NOT NULL, base_price REAL NOT NULL, available_seats INTEGER NOT NULL)")
        cursor.execute("CREATE TABLE IF NOT EXISTS tickets (ticket_token TEXT PRIMARY KEY, username TEXT NOT NULL, route_id TEXT NOT NULL, price_paid REAL NOT NULL, status TEXT NOT NULL)")
        cursor.execute("SELECT COUNT(*) FROM routes")
        if cursor.fetchone() == 0:
            cursor.executemany("INSERT INTO routes VALUES (?, ?, ?, ?)", [("R101", "Lagos Central", 25.0, 5), ("R102", "Abuja Express", 75.0, 10)])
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
            if not route: return {"status": "Failed", "reason": "Invalid route identity"}
            destination, fixed_price, available_seats = route
            if available_seats <= 0: return {"status": "Failed", "reason": f"Sold Out! No seats remaining for {destination}"}
            unique_token = f"PASS-{uuid.uuid4().hex[:10].upper()}"
            cursor.execute("UPDATE routes SET available_seats = available_seats - 1 WHERE route_id = ?", (route_id,))
            cursor.execute("INSERT INTO tickets VALUES (?, ?, ?, ?, ?)", (unique_token, username, route_id, fixed_price, "ACTIVE"))
            conn.commit()
            return {"status": "Success", "token": unique_token, "destination": destination, "price": fixed_price}
        except Exception as e:
            conn.rollback()
            return {"status": "Failed", "reason": str(e)}
        finally:
            conn.close()
