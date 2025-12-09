from typing import List
class Solution:
    def __init__(self, file_path):
        self.file_path = file_path
        self.data = self.read_text_file()
    
    def read_text_file(self):
        try:
            with open(self.file_path, "r") as file:
                data = file.read()
        except Exception as e:
            print("FIle not found")
            raise
        return data
    
    def split_bank_data(self):
        return self.data.split()
    
    def convert_str_data_list(self, val_str):
        output = []
        for ch in val_str:
            output.append(int(ch))
        return output
    
    def convert_bank_data(self, data):
        output: List[List[int]] = []
        for val in data:
            output.append(self.convert_str_data_list(val))
        return output
    
    def find_max_joltage(self, val):
        if len(val) == 1: return val[0]

        first_value, first_index = val[0], 0
        for i in range(0, len(val) - 1):
            if val[i] > first_value:
                first_index = i
                first_value = val[i]
        
        second_value, second_index = val[first_index + 1], first_index + 1
        for i in range(first_index + 1, len(val)):
            if val[i] > second_value:
                second_index = i
                second_value = val[i]
        return first_value * 10 + second_value
    
    def process_data(self):
        bank_data: List[str] = self.split_bank_data()
        bank_data_list: List[List[int]] = self.convert_bank_data(bank_data)
        total_joltage = 0
        for val in bank_data_list:
            total_joltage += self.find_max_joltage(val)
        return total_joltage

class ModifiedSolution(Solution):
    def find_next_max(self, val, start, end):
        value, index = val[start], start
        for i in range(start, end + 1):
            if val[i] > value:
                index = i
                value = val[i]
        return value, index

    def find_max_joltage(self, val):
        K = 12
        joltage = 0
        start = 0 
        n = len(val)
        for picked in range(K):
            remaining = K - picked
            end = n - remaining
            if start < n:
                k, index = self.find_next_max(val, start, end)
                start = index + 1
                joltage = joltage * 10 + k
        return joltage

if __name__ == "__main__":
    data_file = "./year_2025/data/day3_battery_bank.txt"
    solution = Solution(data_file)
    print(f"Total output joltage: {solution.process_data()}")
    modified_solution = ModifiedSolution(data_file)
    print(f"Total output joltage: {modified_solution.process_data()}")