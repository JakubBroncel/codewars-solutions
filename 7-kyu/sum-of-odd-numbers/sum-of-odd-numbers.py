# let x be the index of the first odd number in the row,
# it is: 1, 2, 4, 7, 11, 16 so the formula is: 1 + the last one + y. 
# The y is iterator that grows by one (starting from 0 (from 3rd iteration)):
​
def row_sum_odd_numbers(n):
    y = 0
    x = 0 # this is the index of an odd number. It is always the first one in the row, the formula is: if x = 2: odd number is 3, if x = 3: odd number is 5, etc...
    counter = 0
    total = 0
    n_1 = n
    n_2 = n
​
    while n_1 > 0:
        if counter > 1:
            y += 1
        
        x = 1 + x + y
        counter += 1
        n_1 -= 1
​
    current_odd = (x*2)-1
​
    while n_2 > 0:
        total += current_odd
        current_odd += 2
        n_2 -= 1
​
    return total
​
​
print(row_sum_odd_numbers(1))