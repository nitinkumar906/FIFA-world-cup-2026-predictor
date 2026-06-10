from teams import teams
from display import show_preview
from predictor import predict_winner
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

def format_form(form): #function to get the recent form betweens the teams please do note the API only gives head to head data till 2024
    result = ""
    for r in form:
        if r == "W":
            result += "[bold green] W [/bold green]"
        elif r == "D":
            result += "[bold yellow] D [/bold yellow]"
        else:
            result += "[bold red] L [/bold red]"
    return result

#  TITLE AND TEAM DATABASE ---
console.print(Panel("🏆 FIFA World Cup 2026 Predictor 🏆", style="bold yellow", expand=False))

table = Table(title="Available Teams", title_style="bold yellow")
table.add_column("Team", style="cyan")
table.add_column("Star Player", style="yellow")

for team in teams:
    table.add_row(team, teams[team]["star_player"])

console.print(table)
console.print()

# --- FIRST TEAM SELECTION ---
while True:
    your_team = input("Select your 1st winning team: ")
    
    if your_team in teams:
        console.print(f"[bold green]Great choice! You selected {your_team}.[/bold green]\n")
        break  
    else:
        console.print("[bold red]That team is not in our database. Please try again.[/bold red]\n")

# --- SECOND TEAM SELECTION ---     
while True:     
    your_team1 = input("Select your 2nd winning team: ")    
    
    if your_team1 == your_team: #avoiding the error possible of selecting the same team 
        console.print("[bold red]Error: You selected the same team both times! Please pick a different opponent.[/bold red]\n")
        
    elif your_team1 in teams:
        console.print(f"[bold green]Great choice! You selected {your_team1}.[/bold green]\n")
        break  
        
    else:
        console.print("[bold red]That team is not in our database. Please try again.[/bold red]\n")

# --- THE MATCH ---
show_preview(your_team, your_team1, teams)       

winner, chance, form1, form2 = predict_winner(your_team, your_team1) #data from predict file 

console.print(f"\n[bold]Form {your_team}:[/bold]{format_form(form1)}")
console.print(f"[bold]Form {your_team1}:[/bold]{format_form(form2)}")
console.print(Panel(f"🏆 {winner} with {chance}% chance will win!", 
                    border_style="green", expand=False))