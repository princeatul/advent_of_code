from year_2025.code.solution3 import Solution, ModifiedSolution
import pytest

FILE_PATH = "tests/year_2025/data/day3_battery_bank.txt"
solution = Solution(FILE_PATH)
modified_solution = ModifiedSolution(FILE_PATH)


def test_read_txt_file():
    assert solution.read_text_file() == """987654321111111
811111111111119
234234234234278
818181911112111"""

def test_split_bank_data():
    assert solution.split_bank_data() == ["987654321111111", "811111111111119", "234234234234278", "818181911112111"]

@pytest.mark.parametrize(
        "val, expected",
        [
            ("987654321111111", [9,8,7,6,5,4,3,2,1,1,1,1,1,1,1]),
            ("811111111111119", [8,1,1,1,1,1,1,1,1,1,1,1,1,1,9]),
            ("234234234234278", [2,3,4,2,3,4,2,3,4,2,3,4,2,7,8]),
            ("818181911112111", [8,1,8,1,8,1,9,1,1,1,1,2,1,1,1])
        ]
)
def test_convert_str_data_list(val, expected):
    assert solution.convert_str_data_list(val) == expected

@pytest.mark.parametrize(
        "val, expected",
        [
            (["987654321111111", "811111111111119", "234234234234278", "818181911112111"], 
             [[9,8,7,6,5,4,3,2,1,1,1,1,1,1,1], [8,1,1,1,1,1,1,1,1,1,1,1,1,1,9], [2,3,4,2,3,4,2,3,4,2,3,4,2,7,8], [8,1,8,1,8,1,9,1,1,1,1,2,1,1,1]])
        ]
)
def test_convert_bank_data(val, expected):
    assert solution.convert_bank_data(val) == expected

@pytest.mark.parametrize(
        "val, expected",
        [
            ([9,8,7,6,5,4,3,2,1,1,1,1,1,1,1], 98),
            ([8,1,1,1,1,1,1,1,1,1,1,1,1,1,9], 89),
            ([2,3,4,2,3,4,2,3,4,2,3,4,2,7,8], 78),
            ([8,1,8,1,8,1,9,1,1,1,1,2,1,1,1], 92)
        ]
)
def test_find_max_joltage(val, expected):
    assert solution.find_max_joltage(val) == expected

def test_process_data():
    assert solution.process_data() == 357

@pytest.mark.parametrize(
        "val, expected",
        [
            ([9,8,7,6,5,4,3,2,1,1,1,1,1,1,1], 987654321111),
            ([8,1,1,1,1,1,1,1,1,1,1,1,1,1,9], 811111111119),
            ([2,3,4,2,3,4,2,3,4,2,3,4,2,7,8], 434234234278),
            ([8,1,8,1,8,1,9,1,1,1,1,2,1,1,1], 888911112111),
        ]
)
def test_modified_find_max_joltage(val, expected):
    assert modified_solution.find_max_joltage(val) == expected