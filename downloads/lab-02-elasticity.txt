import threading
import time
import queue

# Define the workload function
def process_task(task_id):
    print(f"Processing Task {task_id}")
    time.sleep(1)  # Simulate work
    print(f"Task {task_id} completed")

# Worker thread function
def worker(task_queue, thread_id):
    while True:
        try:
            task_id = task_queue.get(timeout=2)
            print(f"[Thread-{thread_id}] picked Task-{task_id}")
            process_task(task_id)
            task_queue.task_done()
        except queue.Empty:
            print(f"[Thread-{thread_id}] no more tasks. Exiting...")
            break

# Simulate elasticity
def simulate_elasticity():
    task_queue = queue.Queue()

    # Initial workload (e.g. 5 tasks)
    for i in range(5):
        task_queue.put(i)

    # Initial number of threads
    num_threads = 2
    threads = []

    print("\nStarting with 2 worker threads...\n")

    for t_id in range(num_threads):
        t = threading.Thread(target=worker, args=(task_queue, t_id))
        t.start()
        threads.append(t)

    # Simulate sudden workload increase
    time.sleep(3)
    print("\nWorkload increased! Adding more tasks and more threads...\n")
    
    # Add more tasks
    for i in range(5, 15):
        task_queue.put(i)

    # Add more threads
    for t_id in range(2, 5):
        t = threading.Thread(target=worker, args=(task_queue, t_id))
        t.start()
        threads.append(t)

    # Wait for all tasks to finish
    for t in threads:
        t.join()

    print("\nAll tasks completed. Resources scaled elastically.\n")

# Run the simulation
simulate_elasticity()
