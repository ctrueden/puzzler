#!/usr/bin/env python3

import sys
sys.path.append('.')
from ball_sort import ball_sort, generate_random_puzzle

def test_solvability(tubes, capacity, num_tests=100):
    """Test multiple random configurations to find unsolvable cases."""
    solvable_count = 0
    unsolvable_count = 0

    print(f"Testing {num_tests} random configurations with {tubes} tubes, capacity {capacity}")

    for i in range(num_tests):
        test_balls = generate_random_puzzle(tubes, capacity)
        moves = ball_sort(tubes, capacity, test_balls)

        if moves:
            solvable_count += 1
        else:
            # Check if it's already solved (empty moves) vs truly unsolvable
            tubes_list = [list(tube) for tube in test_balls]
            empty_count = sum(1 for tube in tubes_list if not tube)
            already_solved = (empty_count == 1 and
                            all(len(tube) == capacity-1 and len(set(tube)) == 1
                                for tube in tubes_list if tube))

            if already_solved:
                solvable_count += 1  # Already solved counts as solvable
                print(f"ALREADY SOLVED configuration #{i+1}: {test_balls}")
            else:
                unsolvable_count += 1
                print(f"UNSOLVABLE configuration #{i+1}: {test_balls}")

    print(f"\nResults:")
    print(f"Solvable: {solvable_count}/{num_tests} ({100*solvable_count/num_tests:.1f}%)")
    print(f"Unsolvable: {unsolvable_count}/{num_tests} ({100*unsolvable_count/num_tests:.1f}%)")

    return solvable_count, unsolvable_count

if __name__ == "__main__":
    # Test different configurations
    test_solvability(4, 3, 50)
    print()
    test_solvability(5, 4, 50)