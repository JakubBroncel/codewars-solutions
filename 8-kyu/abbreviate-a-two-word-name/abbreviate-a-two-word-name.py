def abbrev_name(name):
    initial_1 = name[0]
    surname = name.split(" ")
    initial_2 = str(surname[1])
​
    return initial_1.upper() + "." + initial_2[0].upper()