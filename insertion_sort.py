import logging
import random
import time
from visualisation import visualize_sorting

logging.basicConfig(
    level=logging.INFO,
    filename="insertion_sort.log",
    filemode="w",
    encoding="utf-8",
    format="%(asctime)s %(levelname)s %(message)s"
)


def insertion_sort_visualisation(nums):  
    for i in range(1, len(nums)):
        item_to_insert = nums[i]
        j = i - 1
        while j >= 0 and nums[j] > item_to_insert:
            nums[j + 1] = nums[j]
            j -= 1
            yield nums.copy()
        nums[j + 1] = item_to_insert
        yield nums.copy()
    yield "finish"

def insertion_sort(nums):
    nums = list(nums)
    for i in range(1, len(nums)):
        item_to_insert = nums[i]
        j = i - 1
        while j >= 0 and nums[j] > item_to_insert:
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = item_to_insert
    return nums

nums = [random.randint(1, 50) for _ in range(15)]
nums1 = nums.copy()
logging.info(f"Исходный массив: {nums}")
# visualize_sorting(insertion_sort_visualisation, nums, title="Insertion Sort")
timeStarting = time.time()
logging.info(insertion_sort(nums1))
timeFinish = time.time()
logging.info(f'Время выполнение только сортировки: {timeFinish - timeStarting}')