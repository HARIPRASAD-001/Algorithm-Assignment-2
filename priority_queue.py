# priority_queue.py
# Max-Heap based Priority Queue (highest priority = largest number)

class Task:
    def __init__(self, task_id, priority, description="", arrival_time=0, deadline=None):
        self.task_id = task_id
        self.priority = priority          # higher number = higher priority
        self.description = description
        self.arrival_time = arrival_time
        self.deadline = deadline

    def __lt__(self, other):  # for heap comparisons (we use max-heap → invert logic)
        return self.priority < other.priority

    def __str__(self):
        return f"Task-{self.task_id} (prio={self.priority}, desc='{self.description}')"


class PriorityQueue:
    def __init__(self):
        self.heap = []          # list acting as binary heap
        self.size = 0

    def _parent(self, i):
        return (i - 1) // 2

    def _left(self, i):
        return 2 * i + 1

    def _right(self, i):
        return 2 * i + 2

    def _sift_up(self, i):
        while i > 0 and self.heap[self._parent(i)].priority < self.heap[i].priority:
            self.heap[self._parent(i)], self.heap[i] = self.heap[i], self.heap[self._parent(i)]
            i = self._parent(i)

    def _sift_down(self, i):
        largest = i
        left = self._left(i)
        right = self._right(i)

        if left < self.size and self.heap[left].priority > self.heap[largest].priority:
            largest = left
        if right < self.size and self.heap[right].priority > self.heap[largest].priority:
            largest = right

        if largest != i:
            self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
            self._sift_down(largest)

    def insert(self, task):
        """O(log n)"""
        self.heap.append(task)
        self.size += 1
        self._sift_up(self.size - 1)

    def extract_max(self):
        """O(log n)"""
        if self.is_empty():
            raise IndexError("Priority queue is empty")
        
        max_task = self.heap[0]
        # Move last element to root
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        self.size -= 1
        
        if self.size > 0:
            self._sift_down(0)
        
        return max_task

    def increase_key(self, index, new_priority):
        """O(log n) — assumes index is valid"""
        if new_priority < self.heap[index].priority:
            raise ValueError("New priority is lower — use decrease_key for min-heap behavior")
        
        self.heap[index].priority = new_priority
        self._sift_up(index)

    def is_empty(self):
        return self.size == 0

    def __len__(self):
        return self.size

    def __str__(self):
        return f"Queue(size={self.size}): " + ", ".join(str(t) for t in self.heap[:min(8, self.size)])
