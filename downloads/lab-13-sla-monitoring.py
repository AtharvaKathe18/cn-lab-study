import requests
import time

# List of service endpoints
service_endpoints = [
    "https://www.google.com",
    "https://github.com",
    "https://www.wikipedia.org",
    "https://www.openai.com"
]

# SLA threshold
SLA_THRESHOLD = 0.8

print("----- SLA Monitoring Started -----\n")

# Monitor each service
for service in service_endpoints:

    try:
        start_time = time.time()

        # Send request with 5-second timeout
        response = requests.get(service, timeout=5)

        end_time = time.time()

        # Calculate response time
        response_time = end_time - start_time

        print("Service:", service)
        print("Status Code:", response.status_code)
        print("Response Time:", round(response_time, 3), "seconds")

        # Check SLA
        if response_time <= SLA_THRESHOLD:
            print("SLA Met")
        else:
            print("SLA Breached")

        print("--------------------------------")

    except requests.exceptions.Timeout:
        print("Service:", service)
        print("Request timed out")
        print("SLA Breached")
        print("--------------------------------")

    except requests.exceptions.RequestException as e:
        print("Service:", service)
        print("Connection Error:", e)
        print("--------------------------------")

print("\n----- SLA Monitoring Completed -----")
