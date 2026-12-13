def sum_array(arr):
    if not arr:
        return 0
    
    min = arr[0]
    numer_of_min = 0
    max = arr[0]
    number_of_max = 0
    sum = 0
    
    
    for item in arr:
        if min > item:
            min = item
​
        if max < item:
            max = item
​
​
    for item in arr:
        if item is max:
            number_of_max += 1
        if item is min:
            numer_of_min += 1
        
        if item is not max and item is not min:
            sum += item
        elif item is max and number_of_max > 1:
            sum += item
        elif item is min and numer_of_min > 1:
            sum += item
​
    return sum