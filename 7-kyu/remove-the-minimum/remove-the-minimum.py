def remove_smallest(numbers):
    input = []
    output = []
    for item in numbers:
        input.append(item)
        
    if input:
        min = input[0]
    for item in input:
        if item < min:
            min = item
    
    for item in input:
        if item != min:
            output.append(item)
        if item == min:
            min = None
        
    
    return output