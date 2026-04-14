# OS CPU Scheduling Simulator

A Python-based simulation of Operating System CPU scheduling algorithms. This project models how an OS kernel handles process queues and CPU bursts, providing insights into wait times and system efficiency.

## 🛠 Technical Highlights
* **Algorithmic Implementations:** Simulates **First-Come, First-Served (FCFS)** and **Round Robin (RR)** scheduling policies.
* **Queue Management:** Utilizes Python's `collections.deque` for efficient $O(1)$ pop/append operations at the ends of the queue, accurately modeling the Ready Queue of a real OS scheduler.
* **Metrics Tracking:** Calculates and logs Total Execution Time and Average Waiting Time to compare algorithm efficiency.
* **I/O Handling:** Capable of reading process workloads dynamically from a text file and generating timeline logs to disk.

## 🚀 Usage

Run the simulation by providing a text file containing processes (PID and Burst Time):
```bash
python sim-schedule.py processes.txt
```
The program will output the metrics to the console and generate detailed timeline files (`schedule_fcfs.txt` and `schedule_rr.txt`).
