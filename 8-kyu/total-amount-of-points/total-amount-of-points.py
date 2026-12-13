def points(games):
    total_points = 0
​
    for game in games:
        x, y = game.split(":")
        x, y = int(x), int(y)
        
        if x > y:
            total_points += 3
        elif x == y:
            total_points += 1
​
    return total_points
​