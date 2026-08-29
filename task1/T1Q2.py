#Q2. Create a class with a function that does selection sort on a list of strings.
#Input a list like Q1, call the function, print the output.

class StringSorter:
    def selectionSort(self, strings, n):
        for i in range(n):
            min_index = i
            for j in range(i + 1, n):
                if strings[j] < strings[min_index]:
                    min_index = j
            strings[i], strings[min_index] = strings[min_index], strings[i]
        return strings

if __name__ == "__main__":
    n = int(input("Enter the number of strings: "))
    strings = []
    for i in range(n):
        strings.append(input(f"Enter string {i+1}: "))

    sorter = StringSorter()
    sorted_strings = sorter.selectionSort(strings, n)
    print(sorted_strings)