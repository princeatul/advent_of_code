class Solution:
    def __init__(self, data_file):
        self.data_file = data_file
        self.rotation = self.read_text_file()

    def read_text_file(self):
        try:
            with open(self.data_file, "r") as file:
                data_str = file.read()
        except Exception as e:
            print(f"Not able to open data file: {e}")
            raise
        return data_str.split()
    
    def get_next_step(self, next_step):
        dir, move = next_step[0], int(next_step[1:])
        return move if dir == "R" else -1 * move
    
    def move_dials(self):
        pos = 50 # starting position
        count = 0 # to count how many times we reach position 0
        for next_step in self.rotation:
            step = self.get_next_step(next_step)
            pos = (pos + step) % 100 
            if pos == 0: 
                count += 1
        return count

class ModifiedSolution(Solution):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
    
    def move_dials(self):
        pos = 50 
        count = 0
        laps = 0
        for next_step in self.rotation:
            step = self.get_next_step(next_step)
            next_pos = (pos + step) % 100
            laps = abs((pos + step) // 100)
            count += laps
            if next_pos == 0 and step <= 0:
                count += 1
            elif pos == 0 and step <= 0:
                count -= 1
            pos = next_pos
        return count
            

if __name__ == "__main__":
    rotation_data = "./year_2025/data/day1_rotation_data.txt"
    solution = ModifiedSolution(rotation_data)
    print(solution.move_dials())
    
