import logging
import random
import time
from visualisation import visualize_sorting

logging.basicConfig(
    level=logging.INFO,
    filename="selection_sort.log",
    filemode="w",
    encoding="utf-8",
    format="%(asctime)s %(levelname)s %(message)s"
)

def selection_sort_generator(nums):
    nums = list(nums)
    n = len(nums)
    for i in range(n):
        lowest_value_index = i
        for j in range(i + 1, n):
            if nums[j] < nums[lowest_value_index]:
                lowest_value_index = j
        nums[i], nums[lowest_value_index] = nums[lowest_value_index], nums[i]
        yield nums.copy()
    yield "finish"

def selection_sort(nums):
    nums = list(nums)
    n = len(nums)
    for i in range(n):
        lowest_value_index = i
        for j in range(i + 1, n):
            if nums[j] < nums[lowest_value_index]:
                lowest_value_index = j
        nums[i], nums[lowest_value_index] = nums[lowest_value_index], nums[i]
    return nums

nums = [random.randint(1, 50) for _ in range(15)]
nums1 = nums.copy()
logging.info(f"Исходный массив: {nums}")
# visualize_sorting(selection_sort_generator, nums, title="Selection Sort")
timeStarting = time.time()
logging.info(f'Итоговый массив: {selection_sort(nums1)}')
timeFinish = time.time()
logging.info(f'Время выполнение только сортировки: {timeFinish - timeStarting}')