import random

#Helper Functions


def generate_random_state(n):
    """
    Generate a random initial board state.
    State is a list where state[col] = row of the queen in that column.
    This guarantees one queen per column (no column conflicts).
    """
    return [random.randint(0, n - 1) for _ in range(n)]


def count_conflicts(state):
    """
    Count the total number of attacking pairs of queens.
    Two queens attack if they share the same row or diagonal.
    Column conflicts are impossible by our state representation.
    """
    n = len(state)
    conflicts = 0
    for i in range(n):
        for j in range(i + 1, n):
            # Same row
            if state[i] == state[j]:
                conflicts += 1
            # Same diagonal
            if abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1
    return conflicts


def get_best_neighbour(state):
    
    n = len(state)
    best_state = state[:]
    best_conflicts = count_conflicts(state)

    for col in range(n):
        for row in range(n):
            if row == state[col]:
                continue  # Skip current position
            neighbour = state[:]
            neighbour[col] = row
            c = count_conflicts(neighbour)
            if c < best_conflicts:
                best_conflicts = c
                best_state = neighbour[:]

    return best_state, best_conflicts


#Hill Climbing Algorithm


def hill_climbing(n, max_restarts=100):
   
    for restart in range(max_restarts):
        # Start from a random state
        current = generate_random_state(n)
        current_conflicts = count_conflicts(current)

        print(f"  Restart {restart + 1}: initial conflicts = {current_conflicts}")

        while True:
            # Find the best neighbouring state
            neighbour, neighbour_conflicts = get_best_neighbour(current)

            # If no improvement, we are at a local optimum
            if neighbour_conflicts >= current_conflicts:
                break

            # Move to the better neighbour
            current = neighbour
            current_conflicts = neighbour_conflicts

            # Goal: zero conflicts → solution found
            if current_conflicts == 0:
                print(f"  ✓ Solution found at restart {restart + 1}!")
                return current

    # All restarts exhausted without a solution
    return None



#Visualisation (text board)


def print_board(state):
    """
    Print the chessboard to the console.
    'Q' marks a queen, '.' marks an empty cell.
    """
    n = len(state)
    print("\n  " + "─" * (n * 2 + 1))
    for row in range(n):
        line = "  | "
        for col in range(n):
            line += "Q " if state[col] == row else ". "
        line += "|"
        print(line)
    print("  " + "─" * (n * 2 + 1))
    print()



#Main


def main():
    n = int(input("Enter N (board size, e.g. 8): ").strip())
    print(f"\nSolving {n}-Queens with Hill Climbing (random restarts)...\n")

    solution = hill_climbing(n, max_restarts=200)

    if solution:
        print(f"\nSolution (queen row per column): {solution}")
        print(f"Conflicts: {count_conflicts(solution)}")
        print_board(solution)
    else:
        print("\nNo solution found within restart limit. Try again.")


if __name__ == "__main__":
    main()
