import threading
import time
# import secure_vault as vault  # Keep your workspace clean
import application as bus

def simulate_passenger_booking(system_instance, username, route_id, traffic_gauge):
    """Simulates a single passenger hitting the network queue."""
    # Check traffic and dynamically trigger the server scaling layer
    system_instance.check_and_scale_infrastructure(traffic_gauge)
    
    # Execute the secure booking pipeline
    result = system_instance.book_ticket(username, route_id)
    
    if result["status"] == "Success":
        print(f"🎟️ [TICKET ISSUED] User: {username} -> Destination: {result['destination']} | Fare: ${result['price']} | Token: {result['token']}")
    else:
        print(f"❌ [BOOKING REJECTED] User: {username} -> Reason: {result['reason']}")

def run_bus_load_test():
    print("==========================================================")
    print("   🚌 CLOUD LAB: HIGH-TRAFFIC BUS PASS LOAD SIMULATOR     ")
    print("==========================================================\n")

    # Initialize the core cloud transit engine instance
    transit_system = bus.CloudBusSystem()

    # --- SIMULATION 1: Normal Low Traffic ---
    print("--- [STAGE 1] Simulating Low, Steady Traffic (2 Users) ---")
    simulate_passenger_booking(transit_system, "alice_commuter", "R101", traffic_gauge=1)
    simulate_passenger_booking(transit_system, "bob_traveler", "R101", traffic_gauge=2)
    print(f"Active infrastructure allocation pods count: {transit_system.active_server_instances}")
    print("----------------------------------------------------------\n")

    # --- SIMULATION 2: Holiday Peak High Traffic (Mass Rush) ---
    print("--- [STAGE 2] Simulating Peak Traffic Rush (10 Concurrent Attacks/Requests) ---")
    print("💡 Notice: Route R101 only has 3 seats left. Watch how it handles high traffic.")
    
    passenger_rush_list = [
        "user_charles", "user_david", "user_edward", "user_fiona", 
        "user_george", "user_hannah", "user_ian", "user_julia", 
        "user_kevin", "user_laura"
    ]
    
    threads = []
    
    # Launch 10 passengers simultaneously using multi-threading
    for index, passenger_name in enumerate(passenger_rush_list):
        # We increase the traffic gauge count to trigger cloud scaling alarms
        simulated_traffic_load = index + 5 
        
        t = threading.Thread(
            target=simulate_passenger_booking, 
            args=(transit_system, passenger_name, "R101", simulated_traffic_load)
        )
        threads.append(t)
        t.start()

    # Wait for all mass requests to process completely
    for t in threads:
        t.join()

    print("\n----------------------------------------------------------")
    print("              🏁 TEST SUITE COMPLETED                     ")
    print(f"🏁 Final Scaled Up Server Instances: {transit_system.active_server_instances}")
    print("==========================================================")

if __name__ == "__main__":
    run_bus_load_test()