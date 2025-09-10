import unittest

# Assuming your HeapSort implementation is in a file named heapsort.py
# and the function is called heap_sort
from heapSort import heapSort

class TestHeapSort(unittest.TestCase):

    def test_unsorted_array(self):
        arr = [5, 2, 9, 1, 5, 6]
        expected = sorted(arr)
        heapSort(arr)
        self.assertEqual(arr, expected)

    def test_already_sorted_array(self):
        arr = [1, 2, 3, 4, 5, 6]
        expected = arr.copy()
        heapSort(arr)
        self.assertEqual(arr, expected)

    def test_array_with_duplicates(self):
        arr = [3, 1, 2, 3, 1, 2]
        expected = sorted(arr)
        heapSort(arr)
        self.assertEqual(arr, expected)

    def test_array_with_negative_numbers(self):
        arr = [-1, -3, 2, 0, -2, 5]
        expected = sorted(arr)
        heapSort(arr)
        self.assertEqual(arr, expected)

    def test_empty_array(self):
        arr = []
        expected = []
        heapSort(arr)
        self.assertEqual(arr, expected)

    def test_single_element_array(self):
        arr = [42]
        expected = [42]
        heapSort(arr)
        self.assertEqual(arr, expected)


    #Test cases implemented by me.        

    def test_all_same_numbers(self):
        arr = [3, 3, 3, 3, 3]
        excepted = [3, 3, 3, 3, 3]
        heapSort(arr)
        self.assertEqual(arr,excepted)

    def test_all_negative_numbers(self):
        arr = [-2, -5, -1, -10, -3, -8]
        excepted = sorted(arr)
        heapSort(arr)
        self.assertEqual(arr,excepted)

    def test_all_zeros(self):
        arr =  [0, 0, 0, 0, 0]
        expected = [0, 0, 0, 0, 0]
        heapSort(arr)
        self.assertEqual(arr, expected)

    def test_mixed_floats(self):
        arr = [ 2.5, 2.3, 10, 6, 7.9, 7]
        expected = sorted(arr)
        heapSort(arr)
        self.assertEqual(arr, expected)

    



if __name__ == "__main__":
    unittest.main()
