# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/1

from ...base import StrSplitSolution, answer

from collections import Counter
from math import prod

class Solution(StrSplitSolution):
    _year = 2026
    _day = 1

    # # @answer(129518750)
    # def part_1(self) -> int:
    #     counts = Counter(self.input).most_common(3)
    #     return prod(int(num) for num, _ in counts)

    # # @answer(284756420)
    # def part_2(self) -> int:
    #     counts = Counter(self.input).most_common()[-3:]
    #     return prod(int(num) for num, _ in counts)

    def multiply_counts(self, l: list) -> int:
        return prod(int(num) for num, _ in l)

    @answer((129518750, 284756420))
    def solve(self) -> tuple[int, int]:
        counts = Counter(self.input).most_common()

        return self.multiply_counts(counts[:3]), self.multiply_counts(counts[-3:])
