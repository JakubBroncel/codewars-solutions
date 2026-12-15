def add_binary(a,b):
​
    answer = ""
    sum = a+b
​
    while (sum > 0):
        answer = str(sum % 2) + answer
        sum = (sum // 2)
​
    return(answer)
​