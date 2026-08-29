#Q6. Improve Q5. Insert each new number so the sublist stays sorted.
#Do not sort after insertion. Hint, find the insertion index using binary search. 

def bin_sort(sublist, num):
    if not sublist:
        sublist.append(num)
        return

    low, high = 0, len(sublist) - 1
    while low <= high:
        mid = (low + high)//2
        if sublist[mid] < num:
            low = mid + 1
        else:
            high = mid - 1

    sublist.insert(low, num)

def sorted_hash_table(nums):
    hash_table = [[] for _ in range(10)]

    for num in nums:
        bin_sort(hash_table[num%10], num)

    return hash_table


n = int(input("Enter number of integers: "))
numbers = []

print(f"Enter {n} integers:")
for i in range(n):
    number = int(input())
    numbers.append(number)

table = sorted_hash_table(numbers)

print("\nHash Table (Sorted):")
for i in range(10):
    print(f"Index {i}: {table[i]}")