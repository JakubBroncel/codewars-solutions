def square_digits(num):
    squared = []
    for item in str(num):
        squared.append(str(int(item) ** 2))
    
    answer = "".join(squared)
    return int(answer)