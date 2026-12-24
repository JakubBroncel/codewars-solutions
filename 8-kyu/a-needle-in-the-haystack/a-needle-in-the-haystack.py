def find_needle(haystack):
    position = 0
    for item in haystack:
        if item == 'needle':
            return f'found the needle at position {position}'
        position += 1