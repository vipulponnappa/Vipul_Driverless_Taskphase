#Q1. Input an integer n, input n strings into a list.
#Create a dictionary where the key is an alphabet and the value is how many times it appears across all the strings. Not case sensitive. Eg for ["Formula", "Manipal"] the output looks like {'f':1, 'o':1, 'a':3 ...}

n = int(input("Enter the number of strings: "))
strings = []
for i in range(n):
    strings.append(input(f"Enter string {i+1}: "))

dictionary = {}
for string in strings:
    string = string.lower()
    for ch in string:
        if ch.isalpha():
            if ch in dictionary:
                dictionary[ch] += 1
            else:
                dictionary[ch] = 1

print(dictionary)