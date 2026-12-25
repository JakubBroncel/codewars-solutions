def remove_every_other(my_list):
    output = []
    i = 0
    for item in my_list:
        if (i % 2) == 0:
            output.append(item)
        i += 1
        
    return output