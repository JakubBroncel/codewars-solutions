def remove_exclamation_marks(s):
    output = ''
​
    for char in s:
        if char == '!':
            pass
        else:
            output += char
            
    return output