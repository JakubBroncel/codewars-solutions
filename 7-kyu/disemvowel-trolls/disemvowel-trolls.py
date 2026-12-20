def disemvowel(string_):
    string_out = ''
    for letter in string_:
        if letter.lower() == 'a' or letter.lower() == 'e' or letter.lower() == 'i' or letter.lower() == 'o' or letter.lower() == 'u':
            pass
        else:
            string_out += letter 
    return string_out