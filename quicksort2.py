
def Quick_Sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]

    left = []
    right = []

    for i in arr[:-1]:
        if i <= pivot:
            left.append(i)
        else:
            right.append(i)

    return Quick_Sort(left) + [pivot] + Quick_Sort(right)


# Main Program
n = int(input("Enter number of elements: "))

arr = []
for i in range(n):
    element = int(input("Enter element: "))
    arr.append(element)

print("Original Array:", arr)

result = Quick_Sort(arr)

print("Sorted Array:", result)
