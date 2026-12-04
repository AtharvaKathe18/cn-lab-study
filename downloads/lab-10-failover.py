import random
import time

# Function to simulate primary server
def primary_server(request):
    # Randomly fail the primary server
    if random.choice([True, False]):
        raise Exception("Primary Server Failed!")
    return f"Primary handled request {request}"

# Function to simulate backup server
def backup_server(request):
    return f"Backup handled request {request}"

# Main failover mechanism
def handle_request(request):
    try:
        result = primary_server(request)
        print(result)
    except Exception as e:
        print(e)
        print("Switching to Backup Server...")
        result = backup_server(request)
        print(result)

# Simulate multiple requests
for i in range(1, 11):
    print(f"\nProcessing Request {i}")
    handle_request(i)
    time.sleep(1)
