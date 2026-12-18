def filter_list(l):
    output = []
    for item in l:
        if isinstance(item, int):
            output.append(item)
    return output