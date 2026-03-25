numbers = [10, 25, 30, 45, 50]

key = int(input("Enter number to search: "))

found =0

for i in range(len(numbers)):
    if numbers[i] == key:
        print("Element found at position", i)
        found = 1
        break
else:
    print("Element not found")