def bubble_sort(a):
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 -i):
            if a[j] > a[j + 1]:
                a[j] , a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a

numbers = [64, 34, 25, 12, 22, 11, 90]
sorted_Numbers = bubble_sort(numbers)

print(sorted_Numbers)