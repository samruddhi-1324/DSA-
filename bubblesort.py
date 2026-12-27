
def Bubble_Sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr


# Main Program
n = int(input("Enter number of elements: "))

arr = []
for i in range(n):
    element = int(input("Enter element: "))
    arr.append(element)

print("Original Array:", arr)

result = Bubble_Sort(arr)

print("Sorted Array:", result)
