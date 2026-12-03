
# DISK SCHEDULING SIMULATOR
# PT 101 - TOPIC 4


# Calculate Head Movement
def movement(sequence):
    moves = []
    for i in range(len(sequence) - 1):
        moves.append(abs(sequence[i + 1] - sequence[i]))
    return moves, sum(moves)


# Display Results
def display(name, head, requests, result):
    seq, moves, total = result
    print("\n---", name, "---")
    print("Initial Head:", head)
    print("Request Queue:", requests)
    print("Service Sequence:", " -> ".join(map(str, seq)))

    for i in range(len(moves)):
        print(seq[i], "->", seq[i + 1], "=", moves[i])

    print("Total Head Movement:", total, "cylinders")


# FCFS Algorithm
def fcfs(head, requests):
    seq = [head] + requests
    moves, total = movement(seq)
    return seq, moves, total


# SSTF Algorithm
def sstf(head, requests):
    remaining = requests.copy()
    seq = [head]
    current = head

    while remaining:
        nearest = min(remaining, key=lambda x: abs(x - current))
        seq.append(nearest)
        remaining.remove(nearest)
        current = nearest

    moves, total = movement(seq)
    return seq, moves, total


# SCAN Algorithm
def scan(head, requests, minimum, maximum, direction):
    left = sorted([x for x in requests if x < head], reverse=True)
    right = sorted([x for x in requests if x >= head])
    seq = [head]

    if direction == "right":
        seq += right
        if left:
            if seq[-1] != maximum:
                seq.append(maximum)
            seq += left
    else:
        left += [x for x in requests if x == head]
        seq += left
        if right:
            seq.append(minimum)
            seq += sorted(right)

    moves, total = movement(seq)
    return seq, moves, total


# Main Program
def main():
    print("=== DISK SCHEDULING SIMULATOR ===")

    try:
        minimum = int(input("Minimum Cylinder: "))
        maximum = int(input("Maximum Cylinder: "))
        head = int(input("Initial Head Position: "))
        requests = list(map(int, input(
            "Request Queue: "
        ).replace(",", " ").split()))
        direction = input("SCAN Direction (left/right): ").lower()

        if minimum >= maximum or not minimum <= head <= maximum:
            print("Invalid disk range or head position.")
            return

        if not requests or any(x < minimum or x > maximum for x in requests):
            print("Invalid or empty request queue.")
            return

        if direction not in ["left", "right"]:
            print("Invalid SCAN direction.")
            return

    except ValueError:
        print("Invalid input. Enter numbers only.")
        return

    results = {
        "FCFS": fcfs(head, requests),
        "SSTF": sstf(head, requests),
        "SCAN": scan(head, requests, minimum, maximum, direction)
    }

    while True:
        print("\n=== MAIN MENU ===")
        print("1. FCFS")
        print("2. SSTF")
        print("3. SCAN")
        print("4. Compare All")
        print("5. Exit")

        choice = input("Select: ")

        if choice in ["1", "2", "3"]:
            name = ["FCFS", "SSTF", "SCAN"][int(choice) - 1]
            display(name, head, requests, results[name])

        elif choice == "4":
            print("\n=== ALGORITHM COMPARISON ===")
            for name, result in results.items():
                print(name, ":", result[2], "cylinders")

            best = min(results, key=lambda x: results[x][2])
            print("Lowest Movement:", best)

        elif choice == "5":
            print("Program Terminated.")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
