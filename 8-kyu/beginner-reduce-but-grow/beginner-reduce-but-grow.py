def grow(arr):
    total = 1
    for i in range(len(arr)):
        total = arr[i] * total
​
    return total