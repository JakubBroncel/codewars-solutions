def find_short(s):
    l = 0
    shortest = s.split(" ")[0]
    for item in s.split(" "):
​
        if len(item) < len(shortest):
            shortest = item
​
    for _ in shortest:
        l += 1
​
    return l