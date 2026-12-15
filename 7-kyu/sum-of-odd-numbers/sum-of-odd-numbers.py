# let the x be the first number in the row of a triangle, and n be the numerator of an odd number, 
# it is: 1, 2, 4, 7, 11, 16 so the formula is: 1 + the last one + (y)= iterator that grows by one (starting from 0 (from second iteration)):
# the amount of numbers in the row = the number of the row
​
#PLEASE MIND: YES, THIS IS 100% TOO COMPLICATED FOR THIS ISSUE, I KNOW
def row_sum_odd_numbers(n):
    y = 0
    x = 0 # this is the numerator of an odd number. It is always the first one in the row, the formula is: if x = 2, the odd number is 3, if x = 3 the odd number is 5, etc...
    counter = 0
    sum = 0
    n_1 = n
    n_2 = n
​
    first_odd_number_in_the_row=1
    while n_1 > 0:
        if counter > 1:
            y += 1
        
        x = 1 + x + y
        counter += 1
        n_1 -= 1
​
    # return x
    first_odd_number_in_the_row = (x*2)-1
    current_odd = first_odd_number_in_the_row
​
    while n_2 > 0:
        sum += current_odd
        current_odd += 2
        n_2 -= 1
​
    return sum