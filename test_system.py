import os
import sys

# 1. Fix the path so Python can find your module
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 2. Import the class from your module
from cloud_redundancy import CloudRedundancySystem

# 3. Define a function to test the system
def test_cloud_system():
    print("Initializing Cloud Redundancy System test...")
    
    # Instantiate your class (adjust arguments if your __init__ requires them)
    system = CloudRedundancySystem()
    
    # Example test: Call a method you've written in your class
    # (Replace 'check_status' with an actual method inside your cloud_redundancy.py)
    try:
        # system.check_status() 
        print("Success: CloudRedundancySystem imported and initialized perfectly!")
    except Exception as e:
        print(f"Error during testing: {e}")

# 4. Run the test if this file is executed directly
if __name__ == "__main__":
    test_cloud_system()