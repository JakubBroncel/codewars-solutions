def past(h, m, s):
    if 0 <= h <=23 and 0 <= m <= 59 and 0 <= s <= 59:
        millisecond_in_h = h*3600000
        millisecond_in_m = m*60000
        millisecond_in_s = s*1000
        return millisecond_in_h+millisecond_in_m+millisecond_in_s
​
    else:
        return "Invalid input time"