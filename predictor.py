from teams import teams

def predict_winner(team1, team2):
    attack1 = teams[team1]["attack"]
    defense1 = teams[team1]["defense"]
    midfield1 = teams[team1]["midfield"]
    
    
    attack2 = teams[team2]["attack"]
    defense2 = teams[team2]["defense"]
    midfield2 = teams[team2]["midfield"]

    score1 = (attack1 * 1.3) + (midfield1 * 1.1) + (defense1 * 0.9)

    score2 = (attack2 * 1.3) + (midfield2 * 1.1) + (defense2 * 0.9)

    team1_chance = (score1 / (score1 + score2)) * 100
    
    
    if score1 > score2:
        winner = team1
    elif score2 > score1:
        winner = team2
    else:
        winner = "It's a tie!"
    
    return winner, round(team1_chance, 1)
