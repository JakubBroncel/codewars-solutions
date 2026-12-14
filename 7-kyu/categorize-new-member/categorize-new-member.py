def open_or_senior(data):
​
    output = []
​
    for player_age, player_handicap in data:
        if (player_age >= 55 and player_handicap > 7):
            output.append("Senior")
        else:
            output.append("Open")
            
​
    return output