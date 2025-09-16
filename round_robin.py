from collections import deque


def round_robin(processes, time_quantum):
    ready_queue=processes
    while ready_queue:
        process=ready_queue.popleft()
        burst_time=process[1]
        if burst_time<=time_quantum:
            print(f"Process {process[0]} completed")
        else:
            burst_time-=time_quantum
            ready_queue.append((process[0], burst_time))
            print(f"Process {process[0]} executed for {time_quantum} time units, remaining time: {burst_time}")

if __name__ == "__main__":
    processes = [("P1", 10), ("P2", 4), ("P3", 6)]
    time_quantum = 3
    round_robin(deque(processes), time_quantum)


    