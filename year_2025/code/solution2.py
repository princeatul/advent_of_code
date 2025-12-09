from typing import List
class Solution:
    def __init__(self, data_file):
        self.data_file = data_file
        self.txt_file_value = self.read_text_file()
    
    def read_text_file(self):
        """Read a text file and returns the value"""
        try:
            with open(self.data_file, "r") as file:
                txt_value = file.read()
        except Exception as e:
            print(f"Not able to read the file: {e}")
            raise
        return txt_value
    
    def split_file_value(self):
        return self.txt_file_value.split(",")
    
    def split_one_product_range(self, val):
        start, end = val.split("-")
        return (int(start), int(end))
    
    def check_invalid_id(self, val):
        new_val = str(val)
        n = len(new_val)
        if n % 2 == 1: return False
        l, r = 0, int(n / 2)
        try:
            while r < n:
                if new_val[l] != new_val[r]:
                    return False
                l += 1
                r += 1
        except Exception as e:
            print(f"range: {r}")
            print(f"val : {new_val}")
            raise
        return True
    
    def process_file(self):
        product_id: List = self.split_file_value()
        invalid_id: List = []

        for val in product_id:
            start, end = self.split_one_product_range(val)
            for product_id in range(start, end + 1):
                if self.check_invalid_id(product_id):
                    invalid_id.append(product_id)
        return sum(invalid_id)

class ModifiedSolution(Solution):
    def check_repeat_pattern(self, val, end):
        pattern = val[: end + 1]
        length = len(pattern)
        if len(pattern) == len(val):
            return False
        
        l, r = end + 1, end + length     
        while l < len(val) or r < len(val):
            new_pattern = val[l : r + 1]
            if pattern != new_pattern: 
                return False
            l += length
            r += length
        return True

    def check_invalid_id(self, val):
        new_val = str(val)  # 999
        n = len(new_val) // 2 # n = 1
        for r in range(n + 1):
            if self.check_repeat_pattern(new_val, r):
                return True
        return False


if __name__ == "__main__":
    product_id_range = "./year_2025/data/day2_invalid_id.txt"
    solution = Solution(product_id_range)
    print(f"Total Sum of invalid id : {solution.process_file()}") 
    solution = ModifiedSolution(product_id_range)
    print(f"Total Sum of invalid id using modified pattern detection: {solution.process_file()}") 