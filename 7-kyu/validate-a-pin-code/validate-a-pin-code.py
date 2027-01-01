def validate_pin(pin):
    for char in pin:
        if char.isdigit():
            pass
        else:
            return False
​
    return True if len(pin) == 4 or len(pin) == 6 else False