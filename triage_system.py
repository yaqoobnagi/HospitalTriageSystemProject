import heapq

class TriageSystem:
    _arrival_counter = 0  # Class-level counter for arrival order

    def __init__(self):
        self._queue = []

    @staticmethod
    def NextArrivalOrder():
        """Return the next arrival order and increment counter."""
        val = TriageSystem._arrival_counter
        TriageSystem._arrival_counter += 1
        return val

    def AddPatient(self, name, severity):
        """Add a new patient to the triage queue."""
        if not name or not (1 <= severity <= 5):
            raise ValueError("Invalid name or severity")
        arrival = TriageSystem.NextArrivalOrder()
        # Use negative severity because heapq is min-heap
        heapq.heappush(self._queue, (-severity, arrival, name))

    def ProcessNext(self):
        """Remove and return the patient with highest priority."""
        if self.IsEmpty():
            return None
        severity, _, name = heapq.heappop(self._queue)
        return (name, -severity)

    def PeekNext(self):
        """Return (without removing) the patient with highest priority."""
        if self.IsEmpty():
            return None
        severity, _, name = self._queue[0]
        return (name, -severity)

    def IsEmpty(self):
        """Return True if the triage queue is empty."""
        return len(self._queue) == 0

    def Size(self):
        """Return the number of patients in the queue."""
        return len(self._queue)

    def Clear(self):
        """Remove all patients from the queue."""
        self._queue = []
