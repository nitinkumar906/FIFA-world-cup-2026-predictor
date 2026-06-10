from teams import teams
from api_stats import get_team_form

def predict_winner(team1, team2):
    # Static ratings
    score1 = (teams[team1]["attack"] * 1.3) + (teams[team1]["midfield"] * 1.1) + (teams[team1]["defense"] * 0.9) #making it own logic attacks wins matches hence increasing attack 
    score2 = (teams[team2]["attack"] * 1.3) + (teams[team2]["midfield"] * 1.1) + (teams[team2]["defense"] * 0.9) #though in reality defense win matches 

    # Fetch live form
    form1, form_score1 = get_team_form(team1) # data from api_stats file 
    form2, form_score2 = get_team_form(team2) # data from api_stats file

    # Add form bonus
    score1 += form_score1 * 1.5 
    score2 += form_score2 * 1.5

    # Probability
    team1_chance = (score1 / (score1 + score2)) * 100 

    if score1 > score2:
        winner = team1
    elif score2 > score1:
        winner = team2
    else:
        winner = "It's a tie!"

    return winner, round(team1_chance, 1), form1, form2
