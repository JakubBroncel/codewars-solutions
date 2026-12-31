def to_jaden_case(string):
    if string:
        output = string[0].upper()
​
    for i in range(len(string)):
        if string[i] == ' ':
            output += ' ' + string[i+1].upper()
​
        elif string[i-1] != ' ' and i != 0:
            output += string[i].lower()
​
    if output is not None:
        return output
    else:
        return 0