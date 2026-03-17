import itertools

# -------------------------------
# Input Data (You can modify this)
# -------------------------------

robots = ["R1", "R2", "R3"]
tasks = ["T1", "T2", "T3"]

# Cost/Time Matrix
cost_matrix = [
    [9, 2, 7],
    [6, 4, 3],
    [5, 8, 1]
]

# -------------------------------
# Display Input
# -------------------------------

def display_data():
    print("\n--- ROBOTS ---")
    for r in robots:
        print(r)

    print("\n--- TASKS ---")
    for t in tasks:
        print(t)

    print("\n--- COST MATRIX ---")
    print("     ", "  ".join(tasks))
    for i in range(len(robots)):
        print(robots[i], cost_matrix[i])


# -------------------------------
# Brute Force Assignment (Optimal)
# -------------------------------

def find_optimal_assignment():
    n = len(robots)
    min_cost = float('inf')
    best_assignment = None
    all_assignments = []

    for perm in itertools.permutations(range(n)):
        total_cost = 0
        assignment = []

        for i in range(n):
            total_cost += cost_matrix[i][perm[i]]
            assignment.append((robots[i], tasks[perm[i]]))

        all_assignments.append((assignment, total_cost))

        if total_cost < min_cost:
            min_cost = total_cost
            best_assignment = assignment

    return best_assignment, min_cost, all_assignments


# -------------------------------
# Save Output to File
# -------------------------------

def save_to_file(all_assignments, best_assignment, min_cost):
    with open("robot_task_allocation_output.txt", "w") as f:

        f.write("ROBOT TASK ALLOCATION OUTPUT\n\n")

        f.write("Robots:\n")
        for r in robots:
            f.write(r + "\n")

        f.write("\nTasks:\n")
        for t in tasks:
            f.write(t + "\n")

        f.write("\nCost Matrix:\n")
        for row in cost_matrix:
            f.write(str(row) + "\n")

        f.write("\nAll Possible Allocations:\n")
        for assign, cost in all_assignments:
            f.write(str(assign) + " Cost=" + str(cost) + "\n")

        f.write("\nOptimal Allocation:\n")
        for r, t in best_assignment:
            f.write(f"{r} -> {t}\n")

        f.write(f"\nMinimum Cost: {min_cost}\n")

        f.write("\nTime Complexity: O(n!) (Brute Force)\n")


# -------------------------------
# Main Execution
# -------------------------------

display_data()

best_assignment, min_cost, all_assignments = find_optimal_assignment()

print("\n--- ALL POSSIBLE ALLOCATIONS ---")
for assign, cost in all_assignments:
    print(assign, "Cost =", cost)

print("\n--- OPTIMAL ALLOCATION ---")
for r, t in best_assignment:
    print(f"{r} -> {t}")

print("\nMinimum Cost =", min_cost)

print("\nTime Complexity: O(n!)")

# Save output
save_to_file(all_assignments, best_assignment, min_cost)

print("\nOutput saved to robot_task_allocation_output.txt")