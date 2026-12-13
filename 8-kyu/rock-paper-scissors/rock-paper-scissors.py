def rps(p1, p2):
    match p1.lower():
        case 'scissors':
            if p2.lower() == 'paper':
                return "Player 1 won!"
            elif p2.lower() == 'rock':
                return "Player 2 won!"
            else:
                return "Draw!"
​
        case 'rock':
            if p2.lower() == 'scissors':
                return "Player 1 won!"
            elif p2.lower() == 'paper':
                return "Player 2 won!"
            else:
                return "Draw!"
​
        case 'paper':
            if p2.lower() == 'rock':
                return "Player 1 won!"
            elif p2.lower() == 'scissors':
                return "Player 2 won!"
            else:
                return "Draw!"