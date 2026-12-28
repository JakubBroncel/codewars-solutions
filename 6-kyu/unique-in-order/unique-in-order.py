def unique_in_order(sequence):
    output = []
    if sequence:
        last_item = sequence[0]
        output.append(last_item)
    
    for item in sequence:
        if item != last_item:
            output.append(item)
            last_item = item
        else:
            pass
    
    return output