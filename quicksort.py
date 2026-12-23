#question 2 

partition = 0
swaps = 0

def quick_sort(arr, low, high):
    global partition, swaps

    if low < high:
        partition += 1

        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1

                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
                    swaps += 1

        if i + 1 != high:
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            swaps += 1

        p = i + 1

        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)


n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

print("Original Array:", arr)

quick_sort(arr, 0, n - 1)

print("Sorted Array:", arr)
print("Number of Partitions:", partition)
print("Number of Swaps:", swaps)