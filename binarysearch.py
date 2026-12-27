
def Binary_Search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid

        elif key < arr[mid]:
            high = mid - 1

        else:
            low = mid + 1

    return -1


# Main Program
n = int(input("Enter number of elements: "))

arr = []
for i in range(n):
    element = int(input("Enter element: "))
    arr.append(element)

arr.sort()

print("Sorted Array:", arr)

key = int(input("Enter element to search: "))

result = Binary_Search(arr, key)

if result != -1:
    print("Element found at position:", result + 1)
else:
    print("Element not found")
