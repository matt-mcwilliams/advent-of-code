# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/3

from ...base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2026
    _day = 3

    def count_squares(self, forest, allow_rotated) -> int:
        
        assert len(forest[0]) == len(forest)

        forest_size = len(forest[0])
        
        square_count = 0
        
        for y1 in range(forest_size):
            for x1 in range(forest_size):
                p1_is_tree = forest[y1][x1] == '#'
                if not p1_is_tree:
                    continue
                for side1_x in range(1, min(forest_size-x1, forest_size-y1)):
                    # side1_y must ensure that y1+side1_y+side1_x < forest_size and x1-side1_y >= 0 
                    max_side1_y = min(forest_size-y1-side1_x, x1+1) if allow_rotated else 1
                    for side1_y in range(0, max_side1_y):
                        p2_is_tree = forest[y1+side1_y][x1+side1_x] == '#'
                        p3_is_tree = forest[y1+side1_y+side1_x][x1+side1_x-side1_y] == '#'
                        p4_is_tree = forest[y1+side1_x][x1-side1_y] == '#'
                        if p2_is_tree and p3_is_tree and p4_is_tree:
                            square_count += 1
            
        return square_count

    

    @answer((411, 2730))
    def solve(self) -> tuple[int, int]:
        return self.count_squares(self.input, False), self.count_squares(self.input, True)
