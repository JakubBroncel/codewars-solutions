def no_space(x):
    output = ''
    for item in x:
        if item == ' ':
            pass
        else:
            output += item
        
    return output