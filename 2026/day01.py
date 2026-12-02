import logging
import math
import os
import time

from TestUtils import TestUtils

logger = logging.getLogger(__name__)


class Puzzle:
    @staticmethod
    def to_ids_number(file):
        ids = []
        with open(file) as f:
            ids = [int(value) for value in f]
        return ids

    def __init__(self, file):
        self.ids = self.to_ids_number(file)
        logger.debug(self.ids)

    def find_ids(self, find_most_often=True):
        counter_by_id = {}
        for item_id in self.ids:
            counter_by_id[item_id] = counter_by_id.get(item_id, 0) + 1
        sorted_ids = sorted(counter_by_id,
                            key=counter_by_id.get,
                            reverse=find_most_often)
        top_3 = sorted_ids[:3]
        return math.prod(top_3)


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    TEST_DATA_DIR: str = os.path.join(os.getcwd(), 'data')
    INPUT_FILE_EXAMPLE: str = os.path.join(TEST_DATA_DIR, 'day01', 'example.txt')
    INPUT_FILE = os.path.join(TEST_DATA_DIR, 'day01', 'input.txt')

    print("-----------------")
    input_file = INPUT_FILE_EXAMPLE
    print("part 1: input file is ", input_file)
    t0 = time.time()
    puzzle = Puzzle(input_file)
    res = TestUtils.check_result_no_arg("part1", 186276, puzzle.find_ids)
    print("part 1: execution time is ", time.time() - t0, " s")
    print("part 1: The result of the multiplication of three most often IDs is ", res)

    print("-----------------")
    input_file = INPUT_FILE
    print("part 1: input file is ", input_file)
    t0 = time.time()
    puzzle = Puzzle(input_file)
    res = TestUtils.check_result_no_arg("part1", 65837772, puzzle.find_ids)
    print("part 1: execution time is ", time.time() - t0, " s")
    print("part 1: The result of the multiplication of three most often IDs is ", res)

    print("-----------------")
    input_file = INPUT_FILE_EXAMPLE
    print("part 1: input file is ", input_file)
    t0 = time.time()
    puzzle = Puzzle(input_file)
    res = TestUtils.check_result("part2", 193050, puzzle.find_ids, False)
    print("part 2: execution time is ", time.time() - t0, " s")
    print("part 2: The result of the multiplication of three least often IDs is ", res)

    print("-----------------")
    input_file = INPUT_FILE
    print("part 1: input file is ", input_file)
    t0 = time.time()
    puzzle = Puzzle(input_file)
    res = TestUtils.check_result("part2", 49776384, puzzle.find_ids, False)
    print("part 2: execution time is ", time.time() - t0, " s")
    print("part 2: The result of the multiplication of three least often IDs is ", res)
