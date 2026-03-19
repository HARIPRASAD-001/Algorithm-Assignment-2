# task_scheduler.py
from priority_queue import PriorityQueue, Task
import random

def simulate_task_scheduler(num_tasks=12):
    pq = PriorityQueue()

    print("=== Task Scheduler Simulation (Highest priority first) ===\n")

    # Generate and insert tasks
    for i in range(1, num_tasks + 1):
        priority = random.randint(1, 100)
        task = Task(
            task_id=i,
            priority=priority,
            description=f"Task {i:02d}",
            arrival_time=random.randint(0, 30)
        )
        pq.insert(task)
        print(f"Arrived & inserted: {task}")

    print("\nExecuting tasks in priority order:\n")

    execution_order = []
    while not pq.is_empty():
        task = pq.extract_max()
        execution_order.append(task)
        print(f"Executed: {task}")

    print("\nFinal execution order (by priority):")
    for t in execution_order:
        print(f"  • {t}")

if __name__ == "__main__":
    simulate_task_scheduler(15)
