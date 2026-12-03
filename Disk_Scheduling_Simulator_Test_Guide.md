# Disk Scheduling Simulator — Demo Defense Test Guide

**Course:** PT 101 / Platform Technologies (BSIT 2112)  
**Target Program:** `main.py` (Disk Scheduling Simulator)

---

## 1. Pre-Demo Environment Checklist

1. Confirm **Python 3.9+** is installed (`python --version` or `python3 --version`).
2. Verify `main.py` is saved in the exact folder you are running from in your terminal/IDE.
3. No external libraries or internet connection are required.

---

## 2. Core Functional Test Cases

### Test Case 1: Sample Run & Algorithm Comparison (Happy Path)
* **Purpose:** Verify input acceptance, individual algorithm outputs (`FCFS`, `SSTF`, `SCAN`), and Option `4` (`Compare All`).
* **Inputs:**
  * Minimum Cylinder: `0`
  * Maximum Cylinder: `199`
  * Initial Head Position: `50`
  * Request Queue: `10 20 30 40 50 60`
  * SCAN Direction: `left`
* **Expected Results:**
  * **FCFS:** Sequence `50 -> 10 -> 20 -> 30 -> 40 -> 50 -> 60` | Total movement: `190` cylinders.
  * **SSTF:** Sequence `50 -> 50 -> 40 -> 30 -> 20 -> 10 -> 60` | Total movement: `110` cylinders.
  * **SCAN (left):** Sequence `50 -> 40 -> 30 -> 20 -> 10 -> 0 -> 60` | Total movement: `110` cylinders.
  * **Option 4 (Compare All):** Displays totals for FCFS, SSTF, and SCAN, and reports `SSTF` as the lowest movement (`min()` tie-break order checks `FCFS`, then `SSTF`, then `SCAN`).
* **Menu Exit:** Select `5` and confirm `Program Terminated.` appears.

### Test Case 2: Comma-Separated Requests & Right SCAN Direction
* **Purpose:** Confirm comma parsing (`.replace(",", " ").split()`) and rightward `SCAN` traversal.
* **Inputs:**
  * Minimum Cylinder: `0`
  * Maximum Cylinder: `199`
  * Initial Head Position: `53`
  * Request Queue: `98, 183, 37, 122, 14, 124, 65, 67`
  * SCAN Direction: `right`
* **Expected Results:**
  * **FCFS:** Total movement: `640` cylinders.
  * **SSTF:** Total movement: `236` cylinders.
  * **SCAN (right):** Visits `65 -> 67 -> 98 -> 122 -> 124 -> 183 -> 199 -> 37 -> 14` | Total movement: `332` cylinders.

### Test Case 3: SCAN Boundary Skip (No Opposite-Side Requests)
* **Purpose:** Demonstrate that `SCAN` does **not** add a boundary hop when no pending requests exist on the opposite side of the starting direction.
* **Inputs:**
  * Minimum Cylinder: `0`
  * Maximum Cylinder: `199`
  * Initial Head Position: `20`
  * Request Queue: `40 60 80`
  * SCAN Direction: `right`
* **Expected Results:**
  * Since no requests are `< 20`, `left` is empty and `199` is **not** added to the sequence.
  * Sequence: `20 -> 40 -> 60 -> 80` | Total movement: `60` cylinders.

---

## 3. Input Validation & Error Handling Tests

Run the program and test each invalid scenario one by one to show your panel how `main.py` handles bad inputs:

| Scenario | Test Input | Expected Program Response |
| :--- | :--- | :--- |
| **Inverted/Equal Range** | Min: `100`, Max: `100` (or Min: `150`, Max: `100`) | Prints `Invalid disk range or head position.` and exits `main()`. |
| **Head Out of Bounds** | Range `0`–`199`, Head: `250` (or `-5`) | Prints `Invalid disk range or head position.` and exits `main()`. |
| **Empty Request Queue** | Press `Enter` with blank input at `Request Queue:` | Prints `Invalid or empty request queue.` and exits `main()`. |
| **Request Out of Bounds** | Range `0`–`199`, Queue: `10 250 30` | Prints `Invalid or empty request queue.` and exits `main()`. |
| **Invalid SCAN Direction** | Direction: `up` | Prints `Invalid SCAN direction.` and exits `main()`. |
| **Non-Numeric Input** | Minimum Cylinder: `abc` | Caught by `except ValueError:`; prints `Invalid input. Enter numbers only.` and exits `main()`. |
| **Invalid Menu Choice** | At `Select:`, enter `9` or `abc` | Prints `Invalid choice!` and redisplays the Main Menu. |

---

## 4. Quick Panel Demo Script (60 Seconds)

1. *"We built a CLI Disk Scheduling Simulator in Python using only built-in functions to compare **FCFS**, **SSTF**, and **SCAN**."*
2. *"First, `main()` collects and validates five inputs: minimum/maximum cylinders, initial head position, comma- or space-separated requests, and SCAN direction."*
3. *"Next, it precomputes each algorithm's service sequence, step-by-step cylinder differences (`abs(next - current)`), and total seek distance."*
4. *"Using the menu, we can inspect individual traces or select **Compare All** to see which algorithm minimizes total head movement."*