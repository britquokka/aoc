import logging
import os
import time

from TestUtils import TestUtils

logger = logging.getLogger(__name__)


class Puzzle:

    @staticmethod
    def to_tree_positions(file):
        with open(file) as f:
            grid = f.read().splitlines()
        # it is a set when created with {}
        coords = {
            (y, x)
            for y, row in enumerate(grid)
            for x, c in enumerate(row) if c == '#'
        }
        return coords

    def __init__(self, file):
        self.coords = self.to_tree_positions(file)

    def find_number_of_squares(self):
        count = 0

        for s0 in self.coords:
            y0, x0 = s0
            coords_same_y = [(y, x) for y, x in self.coords if y == y0 and x > x0]
            for y1, x1 in coords_same_y:
                square_len = x1 - x0
                p2 = (y1 + square_len, x1)
                p3 = (y0 + square_len, x0)
                if p2 in self.coords and p3 in self.coords:
                    count += 1

        return count

    def find_number_of_squares_even_rotated(self):
        count = 0

        for s0 in self.coords:
            y0, x0 = s0
            # all coords located on the right and below
            coords_right_below = [(y, x) for y, x in self.coords if y >= y0 and x > x0]
            for y1, x1 in coords_right_below:
                dx = x1 - x0
                dy = y1 - y0
                # find p2 and p3 for rotated square
                p2 = y2, x2 = (y1 + dx, x1 - dy)
                p3 = (y2 - dy, x2 - dx)
                if p2 in self.coords and p3 in self.coords:
                    count += 1

        return count


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    logging.basicConfig(level=logging.WARNING)
    TEST_DATA_DIR = os.path.join(os.getcwd(), 'data')
    INPUT_FILE_EXAMPLE = os.path.join(TEST_DATA_DIR, 'day03', 'example.txt')
    INPUT_FILE = os.path.join(TEST_DATA_DIR, 'day03', 'input.txt')
    INPUT_FILE_EXAMPLE_P2 = os.path.join(TEST_DATA_DIR, 'day03', 'example_p2.txt')

    print("-----------------")
    input_file = INPUT_FILE_EXAMPLE
    print("part 1: input file is ", input_file)
    start = time.time()
    puzzle = Puzzle(input_file)
    res = TestUtils.check_result_no_arg("part1", 30, puzzle.find_number_of_squares)
    print("part 1: execution time is ", time.time() - start, " s")
    print("part 1: The number of square is  ", res)

    print("-----------------")
    input_file = INPUT_FILE
    print("part 1: input file is ", input_file)
    start = time.time()
    puzzle = Puzzle(input_file)
    res = TestUtils.check_result_no_arg("part1", 387, puzzle.find_number_of_squares)
    print("part 1: execution time is ", time.time() - start, " s")
    print("part 1: The number of square is  ", res)

    print("-----------------")
    input_file = INPUT_FILE_EXAMPLE_P2
    print("part 2: input file is ", input_file)
    start = time.time()
    puzzle = Puzzle(input_file)
    res = TestUtils.check_result_no_arg("part2", 6, puzzle.find_number_of_squares_even_rotated)
    print("part 1: execution time is ", time.time() - start, " s")
    print("part 1: The number of square is  ", res)

    print("-----------------")
    input_file = INPUT_FILE
    print("part 2: input file is ", input_file)
    start = time.time()
    puzzle = Puzzle(input_file)
    res = TestUtils.check_result_no_arg("part1", 1916, puzzle.find_number_of_squares_even_rotated)
    print("part 2: execution time is ", time.time() - start, " s")
    print("part 2: The number of square is  ", res)