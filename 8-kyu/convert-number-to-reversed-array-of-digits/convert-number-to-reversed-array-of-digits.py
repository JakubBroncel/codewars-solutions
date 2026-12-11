def digitize(n):
    text = str(n)
    array=[]
​
    for item in reversed(text):
        array.append(int(item))
​
    return array
​