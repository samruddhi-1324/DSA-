
def Merge_Sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = arr[:mid]
    right = arr[mid:]

    left = Merge_Sort(left)
    right = Merge_Sort(right)

    return Merge(left, right)


def Merge(left, right):
    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Main Program
n = int(input("Enter number of elements: "))

arr = []
for i in range(n):
    element = int(input("Enter element: "))
    arr.append(element)

print("Original Array:", arr)

result = Merge_Sort(arr)

print("Sorted Array:", result)
