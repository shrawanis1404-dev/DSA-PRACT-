
def quicksort(a, low, high):
    if low < high:
        pivot = partition(a, low, high)
        quicksort(a, low, pivot - 1)
        quicksort(a, pivot + 1, high)
def partition(a, low, high):
    pivot = a[low]
    i = low + 1
    j = high
    while True:
        while i <= high and a[i] <= pivot:
            i += 1
        while j >= low and a[j] > pivot:
            j -= 1
        if i < j:
            a[i], a[j] = a[j], a[i]
        else:
            break
    a[low], a[j] = a[j], a[low]

    return j
n = int(input("Enter number of elements:"))
a = []
for i in range(n):
    x = int(input("Enter number:"))
    a.append(x)
print("Original array:", a)
quicksort(a, 0, n - 1)
print("Sorted array:", a)
