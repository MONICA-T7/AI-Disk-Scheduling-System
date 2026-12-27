import matplotlib.pyplot as plt


import csv

def calculate_movement(order, head):

    total = 0
    current = head

    for track in order:
        total += abs(track - current)
        current = track

    return total


# 2. FCFS ALGORITHM

def fcfs(requests, head):

    order = requests[:]

    total = calculate_movement(order, head)

    return order, total


# 3. SSTF ALGORITHM

def sstf(requests, head):

    pending = requests[:]
    order = []
    current = head

    while pending:

        nearest = min(
            pending,
            key=lambda x: abs(x - current)
        )

        order.append(nearest)
        pending.remove(nearest)

        current = nearest

    total = calculate_movement(order, head)

    return order, total


# 4. SCAN ALGORITHM

def scan(requests, head, disk_size, direction):

    lower = sorted(
        [r for r in requests if r < head],
        reverse=True
    )

    upper = sorted(
        [r for r in requests if r >= head]
    )

    if direction == "L":

        order = lower[:]

        if not order or order[-1] != 0:
            order.append(0)

        order += upper

    else:

        order = upper[:]

        if not order or order[-1] != disk_size - 1:
            order.append(disk_size - 1)

        order += lower

    total = calculate_movement(order, head)

    return order, total


# 5. LOOK ALGORITHM

def look(requests, head, direction):

    lower = sorted(
        [r for r in requests if r < head],
        reverse=True
    )

    upper = sorted(
        [r for r in requests if r >= head]
    )

    if direction == "L":

        order = lower + upper

    else:

        order = upper + lower

    total = calculate_movement(order, head)

    return order, total


# 6. AI DECISION ENGINE

def choose_strategy(requests, disk_size):

    spread = max(requests) - min(requests)

    average = sum(requests) / len(requests)

    if len(requests) <= 3:

        return "FCFS", "Small request queue. FCFS is selected for simple sequential processing."

    elif spread <= 0.25 * (disk_size - 1):

        return "SSTF", "Requests are concentrated in a small disk region. SSTF is selected to prioritize nearby requests."

    else:

        return "LOOK", "Requests are distributed across the disk. LOOK is selected to reduce unnecessary movement to disk boundaries."


# 7. REQUEST STATISTICS

def display_statistics(requests, head):

    print("\n========== REQUEST STATISTICS ==========")

    print("Total Requests:", len(requests))

    print("Minimum Cylinder:", min(requests))

    print("Maximum Cylinder:", max(requests))

    print("Average Cylinder:", round(sum(requests) / len(requests), 2))

    print("Initial Head Position:", head)

    print("Request Spread:", max(requests) - min(requests))


# 8. ALGORITHM PERFORMANCE ANALYSIS

def performance_analysis(results):

    print("\n========== PERFORMANCE ANALYSIS ==========")

    movements = [result[1][1] for result in results]

    best_movement = min(movements)

    worst_movement = max(movements)

    for name, result in results:

        total = result[1]

        if worst_movement == best_movement:

            efficiency = 100

        else:

            efficiency = (best_movement / total) * 100

        print(
            name,
            "| Movement:", total,
            "| Relative Efficiency:", round(efficiency, 2), "%"
        )

    best_algorithms = [
        name for name, result in results
        if result[1] == best_movement
    ]

    print("\nMinimum Head Movement:", best_movement)

    print("Best Performing Algorithm(s):", ", ".join(best_algorithms))


# 9. GRAPHICAL COMPARISON

def plot_comparison(results, head):

    plt.figure(figsize=(12, 7))

    for name, result in results:

        order = result[0]

        positions = [head] + order

        steps = list(range(len(positions)))

        plt.plot(
            steps,
            positions,
            marker="o",
            linewidth=2,
            label=name
        )

    plt.title(
        "AI-Based Disk Scheduling Algorithm Comparison",
        fontsize=14
    )

    plt.xlabel("Request Sequence")

    plt.ylabel("Cylinder Position")

    plt.grid(True)

    plt.legend()

    plt.tight_layout()

    plt.show()# 9. CSV REPORT GENERATION

def generate_report(results):

    movements = [result[1][1] for result in results]
    best_movement = min(movements)

    with open("disk_scheduling_report.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Algorithm",
            "Service Order",
            "Total Head Movement",
            "Relative Efficiency (%)",
            "Performance"
        ])

        for name, result in results:

            order = result[0]
            total = result[1]

            efficiency = (best_movement / total) * 100

            if total == best_movement:
                performance = "Best"
            else:
                performance = "Other"

            writer.writerow([
                name,
                order,
                total,
                round(efficiency, 2),
                performance
            ])

    print("\nCSV REPORT GENERATED SUCCESSFULLY!")
    print("File: disk_scheduling_report.csv")


# 10. MAIN PROGRAM

def main():

    print("\n" + "=" * 55)

    print("       AI-BASED DISK SCHEDULING SYSTEM")

    print("=" * 55)

    print("\nEnter Disk Configuration\n")

    # USER INPUT

    try:

        disk_size = int(input("Enter disk size: "))

        head = int(input("Enter initial head position: "))

        requests = list(
            map(
                int,
                input("Enter disk requests separated by spaces: ").split()
            )
        )

        direction = input(
            "Enter initial direction (L/R): "
        ).upper()

    except ValueError:

        print("\nERROR: Please enter valid numerical values.")

        return

    # INPUT VALIDATION

    if disk_size < 2:

        print("ERROR: Disk size must be at least 2.")

        return

    if not requests:

        print("ERROR: Request queue cannot be empty.")

        return

    if not (0 <= head < disk_size):

        print("ERROR: Invalid initial head position.")

        return

    if any(r < 0 or r >= disk_size for r in requests):

        print("ERROR: Disk request is outside the disk range.")

        return

    if direction not in ["L", "R"]:

        print("ERROR: Direction must be L or R.")

        return

    # AI DECISION

    selected, explanation = choose_strategy(
        requests,
        disk_size
    )

    print("\n========== AI DECISION ENGINE ==========")

    print("Selected Algorithm:", selected)

    print("Decision Explanation:", explanation)

    # EXECUTE SELECTED ALGORITHM

    algorithms = {

        "FCFS": fcfs(requests, head),

        "SSTF": sstf(requests, head),

        "SCAN": scan(requests, head, disk_size, direction),

        "LOOK": look(requests, head, direction)

    }

    order, total = algorithms[selected]

    print("\n========== SELECTED ALGORITHM RESULT ==========")

    print("Algorithm:", selected)

    print("Service Order:", order)

    print("Total Head Movement:", total, "cylinders")

    # ALGORITHM COMPARISON

    results = [

        ("FCFS", (fcfs(requests, head))),

        ("SSTF", (sstf(requests, head))),

        ("SCAN", (scan(requests, head, disk_size, direction))),

        ("LOOK", (look(requests, head, direction)))

    ]

    print("\n========== ALGORITHM COMPARISON ==========")

    for name, result in results:

        print(
            name,
            ":",
            result[1],
            "cylinders"
        )

    # STATISTICS

    display_statistics(requests, head)

    # PERFORMANCE ANALYSIS

    performance_analysis(results)

    # GRAPH

    print("\nGenerating Algorithm Comparison Graph...")

    plot_comparison(results, head)

    print("\nPROJECT EXECUTION COMPLETED!")


# ==========================================
# PROGRAM STARTING POINT
# ==========================================

if __name__ == "__main__":

    main()