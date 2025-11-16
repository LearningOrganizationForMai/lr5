from bubble_sort import bubble_sort
from defs import bin1, checkOnPrimeNumber, conversionToNumberSystem, dex, fibbsNumbers, findDividers, sum1
from heapify_sort import heap_sort
from insertion_sort import insertion_sort
from merge_sort import merge_sort
from partition_sort import quickSort
from selection_sort import selection_sort




def test_sum():
    assert sum1(3,4) == 7

def test_bin():
    assert bin1(15) == '1111'

def test_dex():
    assert dex('13A', 16)==314

def test_conversion_to_number_system():
    assert conversionToNumberSystem(15, 2) == '1111'

def test_find_dividers():
    assert findDividers(6) == [1,2,3,6]

def test_fibbs_numbers():
    assert fibbsNumbers(5) == [0,1,1,2,3]

def test_check_on_prime_number():
    assert checkOnPrimeNumber(7) == True

numbers = [5,18,315,64,15,2]


def test_bubble_sort():
    assert bubble_sort(numbers) == [2,5,15,18,64,315]

def test_heap_sort():
    assert heap_sort(numbers) == [2,5,15,18,64,315]

def test_insertion_sort():
    assert insertion_sort(numbers) == [2,5,15,18,64,315]

def test_merge_sort():
    assert merge_sort(numbers) == [2,5,15,18,64,315]

def test_quick_sort():
    assert quickSort(numbers) == [2,5,15,18,64,315]

def test_selection_sort():
    assert selection_sort(numbers) == [2,5,15,18,64,315]
