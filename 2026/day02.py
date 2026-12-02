import logging
import os
import time

from TestUtils import TestUtils

logger = logging.getLogger(__name__)


class Puzzle:
    repeating_pattern = 'roygbv'

    @staticmethod
    def to_instructions(file):
        instructions = []
        with open(file) as f:
            instructions = [line.strip() for line in f]
        return instructions[0]

    def __init__(self, file):
        self.instructions = self.to_instructions(file)
        logger.debug(self.instructions)

    def find_travel_distance(self):
        self.instructions = 'r' + self.instructions
        d = 0
        #for curr_i, next_i in zip(self.instructions, self.instructions[1:]):
        #    d += self.get_distance(curr_i, next_i)
        d = sum([self.get_distance(curr_i, next_i) for curr_i, next_i in zip(self.instructions, self.instructions[1:])])
        return d

    @staticmethod
    def get_distance(curr_i, next_i):
        curr_idx = Puzzle.repeating_pattern.index(curr_i)
        next_idx = Puzzle.repeating_pattern.index(next_i)
        if curr_idx == next_idx:
            d = len(Puzzle.repeating_pattern)
        elif curr_idx < next_idx:
            d = next_idx - curr_idx
        else:
            d = len(Puzzle.repeating_pattern) - curr_idx + next_idx
        return d

    def find_travel_distance_with_rearranged_program(self):
        counter_by_instruction = {}
        for instruction in self.instructions:
            counter_by_instruction[instruction] = counter_by_instruction.get(instruction, 0) + 1
        d = 0
        prev_instruction = 'r'
        pattern = 'r' + self.repeating_pattern[:0:-1]  # 'rvbgyo'
        for instruction in pattern:
            counter = counter_by_instruction.get(instruction, 0)
            if counter > 0:
                d += self.get_distance(prev_instruction, instruction)
                counter -= 1
                if counter > 0:
                    d += counter * 6
                prev_instruction = instruction
        return d


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    logging.basicConfig(level=logging.WARNING)
    TEST_DATA_DIR: str = os.path.join(os.getcwd(), 'data')
    INPUT_FILE_EXAMPLE: str = os.path.join(TEST_DATA_DIR, 'day02', 'example.txt')
    INPUT_FILE = os.path.join(TEST_DATA_DIR, 'day02', 'input.txt')
    INPUT_FILE_EXAMPLE_P2 = os.path.join(TEST_DATA_DIR, 'day02', 'example_p2.txt')

    print("-----------------")
    input_file = INPUT_FILE_EXAMPLE
    print("part 1: input file is ", input_file)
    t0 = time.time()
    puzzle = Puzzle(input_file)
    res = TestUtils.check_result_no_arg("part1", 16, puzzle.find_travel_distance)
    print("part 1: execution time is ", time.time() - t0, " s")
    print("part 1: The distance  is ", res)

    print("-----------------")
    input_file = INPUT_FILE
    print("part 1: input file is ", input_file)
    t0 = time.time()
    puzzle = Puzzle(input_file)
    res = TestUtils.check_result_no_arg("part1", 3564, puzzle.find_travel_distance)
    print("part 1: execution time is ", time.time() - t0, " s")
    print("part 1: The distance  is ", res)

    print("-----------------")
    input_file = INPUT_FILE_EXAMPLE_P2
    print("part 1: input file is ", input_file)
    t0 = time.time()
    puzzle = Puzzle(input_file)
    res = TestUtils.check_result_no_arg("part2", 32, puzzle.find_travel_distance_with_rearranged_program)
    print("part 2: execution time is ", time.time() - t0, " s")
    print("part 2: The distance  is ", res)

    print("-----------------")
    input_file = INPUT_FILE
    print("part 1: input file is ", input_file)
    t0 = time.time()
    puzzle = Puzzle(input_file)
    res = TestUtils.check_result_no_arg("part2", 5713, puzzle.find_travel_distance_with_rearranged_program)
    print("part 2: execution time is ", time.time() - t0, " s")
    print("part 2: The distance  is ", res)