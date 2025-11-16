import random
import time
import logging
from visualisation import visualize_sorting

logging.basicConfig(
    level=logging.INFO,
    filename="bubble_sort.log",
    filemode="w",
    encoding="utf-8",
    format="%(asctime)s %(levelname)s %(message)s"
)

def bubble_sort_visualisation(nums):
    nums = list(nums)
    swapped = True
    while swapped:
        swapped = False
        for i in range(len(nums) - 1):
            yield nums.copy()
            if nums[i] > nums[i + 1]:
                nums[i], nums[i + 1] = nums[i + 1], nums[i]
                swapped = True
    yield nums.copy()
    yield "finish" 

def bubble_sort(nums):
    nums = list(nums)
    n = len(nums)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swapped = True
        if not swapped:
            break
    return nums


nums = [random.randint(1, 50) for _ in range(15)]
nums1 = nums[::]
logging.info(f"Исходный массив: {nums}")
# visualize_sorting(bubble_sort_visualisation, nums, title="Bubble Sort")
timeStarting = time.time()
logging.info(f'Итоговый массив: {bubble_sort(nums1)}')
timeFinish = time.time() 
logging.info(f'Время выполнение только сортировки: {timeFinish - timeStarting}')