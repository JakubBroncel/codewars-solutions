import math
def get_sum(a,b):
    
    if a < b:
        total = 0
        abs_diff = math.fabs(a - b)
        while abs_diff >= 0:
            total += a
            a += 1
            abs_diff -= 1
        return total
 
    elif a > b:
        total = 0
        abs_diff = math.fabs(a - b)
        while abs_diff >= 0:
            total += a
            a -= 1
            abs_diff -= 1
        return total
        
    else:
        return a