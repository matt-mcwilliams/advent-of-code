# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/2

from ...base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2026
    _day = 2

    color_order = 'roygbv'

    def color_distance(self, prev, next):
        prev_index = self.color_order.index(prev)
        next_index = self.color_order.index(next)
        distance = (next_index + 6 - prev_index) % 6
        return 6 if distance == 0 else distance

    @answer(3701)
    def part_1(self) -> int:
        prev_color = 'r'
        total_distance = 0
        for color in self.input[0]:
            total_distance += self.color_distance(prev_color, color)
            prev_color = color
        return total_distance

    @answer(6091)
    def part_2(self) -> int:
        program = self.input[0]
        prev_color = 'r'
        total_distance = 0
        for _ in range(len(self.input[0])):
            max_color_distance_index = ('', 0, -1)
            for index, color in enumerate(program):
                distance = self.color_distance(prev_color, color)
                if distance > max_color_distance_index[1]:
                    max_color_distance_index = (color, distance, index)
            program = program[:max_color_distance_index[2]] + \
                            program[max_color_distance_index[2]+1:]
            total_distance += max_color_distance_index[1]
            prev_color = max_color_distance_index[0]
        return total_distance
            


    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
