from teams import teams
from display import show_preview
from predictor import predict_winner
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

# 2. INITIALIZE CONSOLE ONCE
console = Console()

# --- UI: TITLE AND TEAM DATABASE ---
console.print(Panel("🏆 FIFA World Cup 2026 Predictor 🏆", style="bold green", expand=False))

# Create and print the table OUTSIDE the loop so it only prints once
table = Table(title="Available Teams", title_style="bold yellow")
table.add_column("Team", style="cyan")
table.add_column("Star Player", style="yellow")

for team in teams:
    table.add_row(team, teams[team]["star_player"])

console.print(table)
console.print() # Adds a little blank space before asking for input

# --- FIRST TEAM SELECTION ---
while True:
    your_team = input("Select your 1st winning team: ")
    
    if your_team in teams:
        # Added Rich color formatting to the feedback
        console.print(f"[bold green]Great choice! You selected {your_team}.[/bold green]\n")
        break  
    else:
        console.print("[bold red]That team is not in our database. Please try again.[/bold red]\n")

# --- SECOND TEAM SELECTION ---     
while True:     
    your_team1 = input("Select your 2nd winning team: ")    
    
    if your_team1 == your_team:
        console.print("[bold red]Error: You selected the same team both times! Please pick a different opponent.[/bold red]\n")
        
    elif your_team1 in teams:
        console.print(f"[bold green]Great choice! You selected {your_team1}.[/bold green]\n")
        break  
        
    else:
        console.print("[bold red]That team is not in our database. Please try again.[/bold red]\n")

# --- THE MATCH ---
show_preview(your_team, your_team1, teams)       
winner, chance = predict_winner(your_team, your_team1)

# 3. PRINT RESULT (Using the console we already initialized at the top)
result_text = f"Prediction: [bold cyan]{winner}[/bold cyan] with a [bold yellow]{chance}%[/bold yellow] chance will win the match!"
console.print(Panel(result_text, border_style="green", expand=False))