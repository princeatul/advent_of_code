import pytest

from year_2025.code.solution1 import Solution, ModifiedSolution

file_path = "./tests/year_2025/data/day1_rotation_data.txt"

def test_solution1_get_next_step():
    solution = Solution(file_path)
    assert solution.get_next_step("R76") == 76
    assert solution.get_next_step("L76") == -76

def test_solution1_move_dials():
    solution = Solution(file_path)
    assert solution.move_dials() == 3

def test_solution1_modified_move_dials():
    solution = ModifiedSolution(file_path)
    assert solution.move_dials() == 6