#Q5.Implement a hash table using 2D lists. Input n integers.
#Every number where num % 10 == 0 goes in sublist 0, == 1 goes in sublist 1, and so on. Print the hash table. num % 10

n = int(input("Enter the number of integers: "))
hash_table = [[] for _ in range(10)]

print(f"Enter {n} integers:")
for _ in range(n):
    num = int(input())
    hash_table[num%10].append(num)

print("Hash Table:")
for i in range(10):
    print(f"index {i}: {hash_table[i]}")