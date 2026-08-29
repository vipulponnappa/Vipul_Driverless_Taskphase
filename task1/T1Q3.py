#Q3. Create a class with a function that does binary search in a list of strings.
#Input a list like Q1, sort it using your Q2 function, input a string, search for it. 

from T1Q2 import StringSorter

class StringSearcher:
    def binarySearch(self, strings, key):
        left, right = 0, len(strings) - 1
        while left <= right:
            mid = (left + right) // 2
            if strings[mid] == key:
                return mid
            elif strings[mid] < key:
                left = mid + 1
            else:
                right = mid - 1
        return -1

if __name__ == "__main__":
    n = int(input("Enter the number of strings: "))
    strings = []
    for i in range(n):
        strings.append(input(f"Enter string {i+1}: "))

    sorter = StringSorter()
    sorted_strings = sorter.selectionSort(strings, n)

    searcher = StringSearcher()
    key = input("Enter the string to search for: ")
    loc_index = searcher.binarySearch(sorted_strings, key)
    if loc_index != -1:
        print(f"String '{key}' found at index {loc_index}")
    else:
        print(f"String '{key}' not found")