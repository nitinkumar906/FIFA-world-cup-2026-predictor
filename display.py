from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

def show_preview(team1, team2, teams_dict):
    # 1. Grab stats for Team 1
    t1_attack = teams_dict[team1]["attack"]
    t1_defense = teams_dict[team1]["defense"]
    t1_midfield = teams_dict[team1]["midfield"]
    t1_star = teams_dict[team1]["star_player"]

    # Grab stats for Team 2
    t2_attack = teams_dict[team2]["attack"]
    t2_defense = teams_dict[team2]["defense"]
    t2_midfield = teams_dict[team2]["midfield"]
    t2_star = teams_dict[team2]["star_player"]

    # 2. Build the multiline info strings
    team1_info = f"Attack:   {t1_attack}\nDefense:  {t1_defense}\nMidfield: {t1_midfield}\nStar: {t1_star}"
    team2_info = f"Attack:   {t2_attack}\nDefense:  {t2_defense}\nMidfield: {t2_midfield}\nStar: {t2_star}"

    # 3. Wrap each string in a colored Panel
    panel1 = Panel(team1_info, title=f"[bold cyan]{team1}[/bold cyan]", border_style="cyan")
    panel2 = Panel(team2_info, title=f"[bold red]{team2}[/bold red]", border_style="red")

    # 4. Build the invisible layout grid
    layout = Table.grid(padding=2) # padding=2 gives some breathing room
    layout.add_column()
    layout.add_column(justify="center", vertical="middle") # Centers the VS text
    layout.add_column()

    # 5. Place the panels and the VS text into the invisible columns
    layout.add_row(panel1, "[bold yellow] ⚔️ VS ⚔️ [/bold yellow]", panel2)

    # 6. Print the entire layout to the screen
    console.print()
    console.print(layout)
    console.print()