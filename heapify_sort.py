import logging
import random
import time
from visualisation import visualize_sorting

logging.basicConfig(
    level=logging.INFO,
    filename="heap_sort.log",
    filemode="w",
    encoding="utf-8",
    format="%(asctime)s %(levelname)s %(message)s"
)

def heapify(nums, heap_size, root_index):  
    largest = root_index
    left_child = (2 * root_index) + 1
    right_child = (2 * root_index) + 2

    if left_child < heap_size and nums[left_child] > nums[largest]:
        largest = left_child

    if right_child < heap_size and nums[right_child] > nums[largest]:
        largest = right_child

    if largest != root_index:
        nums[root_index], nums[largest] = nums[largest], nums[root_index]
        heapify(nums, heap_size, largest)

def heap_sort_visualisation(nums):  
    n = len(nums)

    for i in range(n, -1, -1):
        heapify(nums, n, i)
        yield nums.copy()

    for i in range(n - 1, 0, -1):
        nums[i], nums[0] = nums[0], nums[i]
        yield nums.copy()
        heapify(nums, i, 0)
        yield nums.copy()

    yield "finish"

def heap_sort(nums):
    nums = list(nums)
    n = len(nums)
    for i in range(n // 2 - 1, -1, -1):
        heapify(nums, n, i)
    for i in range(n - 1, 0, -1):
        nums[i], nums[0] = nums[0], nums[i]
        heapify(nums, i, 0) 
    return nums

nums = [random.randint(1, 50) for _ in range(15)]
nums1 = nums.copy()
logging.info(f"Исходный массив: {nums}")
# visualize_sorting(heap_sort_visualisation, nums, title="Heap Sort")
timeStarting = time.time()
logging.info(f"Итоговый массив: {heap_sort(nums1)}")
timeFinish = time.time()
logging.info(f'Время выполнение только сортировки: {timeFinish - timeStarting}')