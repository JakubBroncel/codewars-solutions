def am_i_afraid(day, num):
    match day:
        case 'Monday':
            if num == 12:
                return True
            else:
                return False
        case 'Tuesday':
            if num > 95:
                return True
            else:
                return False
        case 'Wednesday':
            if num == 34:
                return True
            else:
                return False
        case 'Thursday':
            if num == 0:
                return True
            else:
                return False
        case 'Friday':
            if num % 2 == 0:
                return True
            else:
                return False
        case 'Saturday':
            if num == 56:
                return True
            else:
                return False
        case 'Sunday':
            if num == 666 or num == -666:
                return True
            else:
                return False
​