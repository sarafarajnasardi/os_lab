from collections import deque
import round_robin 

def test_round_robin():
    processes = [("P1", 11), ("P2", 4), ("P3", 6)]
    tq = 3
    round_robin.round_robin(deque(processes), tq)

if __name__ == "__main__":
    test_round_robin()
