def get_middle(s):
    length = len(s)
    middle = length // 2
    if (length % 2 == 0):
        return s[middle - 1] + s[middle]
    else:
        return s[middle]