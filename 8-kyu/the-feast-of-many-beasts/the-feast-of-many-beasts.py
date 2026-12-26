def feast(beast, dish):
    first_letter_beast = beast[0]
    last_letter_beast = beast[1]
    
    for letter in beast:
        last_letter_beast = letter
        
    first_letter_dish = dish[0]
    last_letter_dish = dish[1]
    
    for letter in dish:
        last_letter_dish = letter
    
    return True if first_letter_beast == first_letter_dish and last_letter_beast == last_letter_dish else False