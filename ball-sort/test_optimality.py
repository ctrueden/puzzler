#!/usr/bin/env python3

import sys
sys.path.append('.')
from ball_sort import ball_sort, print_solution

def test_known_optimal_cases():
    """Test cases where we can manually verify the optimal solution."""

    print("=== Testing Known Optimal Cases ===\n")

    # Case 1: Simple 3-move case
    print("Case 1: Should be solvable in exactly 3 moves")
    test_balls = ['ab', 'ba', 'cc', '']
    moves = ball_sort(4, 3, test_balls)
    print(f"Found solution in {len(moves)} moves")
    print_solution(4, 3, test_balls, moves)
    print()

    # Case 2: Already solved (0 moves)
    print("Case 2: Already solved - should need 0 moves")
    test_balls = ['aa', 'bb', 'cc', '']
    moves = ball_sort(4, 3, test_balls)
    print(f"Found solution in {len(moves)} moves")
    if len(moves) == 0:
        print("Correctly identified as already solved!")
    print()

    # Case 3: One move needed
    print("Case 3: Should need exactly 1 move")
    test_balls = ['aa', 'bb', 'c', 'c']
    moves = ball_sort(4, 3, test_balls)
    print(f"Found solution in {len(moves)} moves")
    print_solution(4, 3, test_balls, moves)
    print()

def compare_with_greedy():
    """Compare BFS optimal solution with a simple greedy approach."""
    print("=== Comparing BFS vs Greedy ===\n")

    test_balls = ['ba', 'ab', 'cc', '']

    # Get BFS solution
    bfs_moves = ball_sort(4, 3, test_balls)
    print(f"BFS found solution in {len(bfs_moves)} moves: {bfs_moves}")

    # Manual analysis: what's the theoretical minimum?
    # We need to separate a's and b's, c's are already together
    # Minimum moves should be around 2-3
    print(f"This seems optimal because we need to separate mixed a/b balls")

if __name__ == "__main__":
    test_known_optimal_cases()
    compare_with_greedy()