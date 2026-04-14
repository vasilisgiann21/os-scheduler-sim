import sys
from collections import deque

def read_processes(path: str) -> list[tuple[str,int]]:
    """Reads and inserts tuple (PID, BURST) in procs. Ignores empty lines or line starting with 
    '#'."""
    procs = []
    with open(path,"r",encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line[0] != "#":
                list_string = line.split()
                tup = (list_string[0],int(list_string[1]))
                procs.append(tup)
    return procs

def simulate_fcfs(procs: list[tuple[str,int]]) -> tuple[list[str], float, int]:
    """Returns (schedule, avg_wait, total_time)."""
    schedule = []
    avg_wait = 0.0
    total_time = 0
    current_time = 0
    for item in procs:
        pid = item[0]
        burst = item[1]
        for i in range(burst):
            schedule.append(pid)
        avg_wait += current_time
        current_time += burst
        total_time += burst
    if len(procs)>0:    
        avg_wait = avg_wait/len(procs)
    else:
        print("The txt file is empty")
    return schedule, avg_wait, total_time

def simulate_rr(procs: list[tuple[str,int]], quantum: int = 2) -> tuple[list[str], float, int]:
    """Round Robin. Returns (schedule, avg_wait, total_time)."""
    schedule = []
    avg_wait = 0.0
    total_time = 0
    lst = []
    time = {}
    wait = 0
    for item in procs:
        time.update({item[0]: item[1]})
    for item in procs:
        lst.append([item[0],item[1]])
    queu = deque(lst)
    while queu:
        item = queu.popleft()
        if item[1] > quantum:
            total_time += quantum
            schedule.extend([item[0]*quantum)
            item[1] -= quantum
            queu.append(item)
        else:
            total_time += item[1]
            for i in range(item[1]):
                schedule.append(item[0])
            wait += total_time - time[item[0]]
    avg_wait = wait/len(procs)
    return schedule, avg_wait, total_time

def save_schedule(path: str, schedule: list[str]) -> None:
        with open(path, "w" , encoding = "utf-8" ) as f:
            t =  enumerate(schedule)
            for t, pid in t: 
                f.write(f"t={t}: {pid}\n")               
        pass

def main():
    file = sys.argv[1]
    procs = read_processes(file)
    print("Simulating FCFS") 
    schedule_fcfs,avg_wait_fcfs,total_time_fcfs = simulate_fcfs(procs)
    print(f"FCFS Total Time = {total_time_fcfs}")
    print(f"FCFS Average Waiting Time = {avg_wait_fcfs}\n")
    save_schedule("schedule_fcfs.txt",schedule_fcfs)
    print("Simulating Round Robin")
    schedule_rr,avg_wait_rr,total_time_rr = simulate_rr(procs)
    print(f"Round Robin Total Time = {total_time_rr}")
    print(f"Round Robin Average Waiting Time = {avg_wait_rr}")
    save_schedule("schedule_rr.txt",schedule_rr)
    pass

if __name__ == "__main__":
 main()

