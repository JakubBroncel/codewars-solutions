def repeat_str(repeat, string):
    output = ""
​
    while repeat > 0:
        output += string
        repeat -= 1
    
    return output