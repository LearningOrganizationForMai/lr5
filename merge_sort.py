import logging
import random
import time
from visualisation import visualize_sorting

logging.basicConfig(
    level=logging.INFO,
    filename="merge_sort.log",
    filemode="w",
    encoding="utf-8",
    format="%(asctime)s %(levelname)s %(message)s"
)

def merge_sort_generator(nums):
    nums = list(nums)
    states = [nums.copy()] 
    def merge_sort_rec(a, start, end):
        if end - start <= 1:
            return a[start:end]
        mid = (start + end) // 2
        left = merge_sort_rec(a, start, mid)
        right = merge_sort_rec(a, mid, end)

        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
            temp = a.copy()
            temp[start : start + len(merged) + len(left) - i + len(right) - j] = (
                merged + left[i:] + right[j:]
            )
            states.append(temp.copy())

        merged.extend(left[i:])
        merged.extend(right[j:])
        a[start:end] = merged
        return merged

    merge_sort_rec(nums, 0, len(nums))

    for state in states:
        yield state
    yield "finish" 

def merge_sort(nums):
    if len(nums) <= 1:
        return list(nums)
    
    mid = len(nums) // 2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])
    
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

nums = [random.randint(1, 50) for _ in range(15)]
nums1 = nums.copy()
logging.info(f"Исходный массив: {nums}")
# visualize_sorting(merge_sort_generator, nums, title="Merge Sort")
timeStarting = time.time()
logging.info(f"Итоговый массив: {merge_sort(nums1)}")
timeFinish = time.time()
logging.info(f'Время выполнение только сортировки: {timeFinish - timeStarting}')