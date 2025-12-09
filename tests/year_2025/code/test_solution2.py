import pytest
import importlib
import year_2025.code.solution2 as solution2

importlib.reload(solution2)

FILE_PATH = "./tests/year_2025/data/day2_invalid_id.txt"
SOLUTION = solution2.Solution(FILE_PATH)
MODIFIED_SOLUTION = solution2.ModifiedSolution(FILE_PATH)

FILE_VALUE = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"
FILE_VALUE_LIST = ["11-22", "95-115", "998-1012", "1188511880-1188511890", "222220-222224", "1698522-1698528", "446443-446449", "38593856-38593862", "565653-565659", "824824821-824824827", "2121212118-2121212124"]

def test_read_txt_file():
    assert SOLUTION.read_text_file() == FILE_VALUE

def test_split_file_value():
    assert SOLUTION.split_file_value() == FILE_VALUE_LIST

def test_split_one_product_range():
    val = "38593856-38593862"
    assert SOLUTION.split_one_product_range(val) == (38593856, 38593862)

def test_process_file():
    assert SOLUTION.process_file() == 1227775554

@pytest.mark.parametrize(
        "val, expected",
        [
            (11, True),
            (22, True),
            (99, True),
            (1010, True),
            (12, False),
            (446443, False),
            (123, False),
        ]
)
def test_check_invalid_id(val, expected):
    assert SOLUTION.check_invalid_id(val) == expected

def test_process_file():
    assert MODIFIED_SOLUTION.process_file() == 4174379265

@pytest.mark.parametrize(
        "val, expected",
        [
            (11, True),
            (22, True),
            (99, True),
            (1010, True),
            (12, False),
            (446443, False),
            (123, False),
            (999, True),
            (1188511885, True),
            (222222, True),
            (2222223, False),
            (38593859, True),
            (565656, True),
        ]
)
def test_modified_check_invalid_id(val, expected):
    assert MODIFIED_SOLUTION.check_invalid_id(val) == expected