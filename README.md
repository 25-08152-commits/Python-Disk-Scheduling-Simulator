# Disk Scheduling Simulator

A command-line Python program that simulates and compares **FCFS (First-Come, First-Served)**, **SSTF (Shortest Seek Time First)**, and **SCAN (Elevator Algorithm)** disk scheduling algorithms using only Python's standard built-in features.

## Course & Team Information
* **Course & Section:** PT 101 / Platform Technologies — BSIT 2112
* **Institution:** Batangas State University — The National Engineering University (Alangilan Campus)
* **Instructor:** Mr. Joseph Cortez
* **Team Members:**
  * Aclan, Janiel Donreb L.
  * Arce Jr., Homer E.
  * Comia, Patrick James S.
  * Cruz, Brandon V.

## Features
* Validates disk bounds, initial head position, request queue entries, and SCAN direction (`left` or `right`).
* Accepts cylinder requests separated by spaces or commas.
* Calculates per-step movement (`abs(next_cylinder - current_cylinder)`) and total head movement in cylinders.
* Provides an interactive menu to view individual algorithm traces (`FCFS`, `SSTF`, `SCAN`), compare all algorithms side by side, and exit cleanly.

## Requirements & How to Run
1. Install **Python 3.9 or later** (no external libraries or internet connection required).
2. Open a terminal or command prompt in the project directory.
3. Run the simulator:
   ```bash
   python main.py
   ```
   *(On some systems, use `python3 main.py`.)*

## Sample Input
```text
Minimum Cylinder: 0
Maximum Cylinder: 199
Initial Head Position: 50
Request Queue: 10 20 30 40 50 60
SCAN Direction (left/right): left
```

## Repository Contents
* `main.py` — Main Disk Scheduling Simulator source code.
* `README.md` — Project overview, setup instructions, and sample inputs.
* `test_guide.md` — Functional test cases, validation checks, and demo defense walkthrough.
* `PT-PROJECT PROPOSAL.pdf` — Project user guide and proposal documentation.