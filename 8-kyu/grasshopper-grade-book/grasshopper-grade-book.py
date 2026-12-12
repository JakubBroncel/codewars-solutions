def get_grade(s1, s2, s3):
    avg = int((s1+s2+s3) / 3)
​
    if avg in range(90, 101):
        return "A"
    elif avg in range(80, 91):
        return "B"
    elif avg in range(70, 81):
        return "C"
    elif avg in range(60, 71):
        return "D"
    else:
        return "F"