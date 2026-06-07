from rich.console import Console
from rich.panel import Panel
from rich.text import Text

# Initialize the rich console
console = Console()

def show_preview(team1, team2, teams_dict):
    # Grab just the attack stats for this example
    t1_atk = teams_dict[team1]["attack"]
    t2_atk = teams_dict[team2]["attack"]
    
    # Create a beautifully formatted string using rich's color tags
    match_details = (
        f"[bold cyan]{team1}[/bold cyan] vs [bold magenta]{team2}[/bold magenta]\n\n"
        f"Attack: {t1_atk}       Attack: {t2_atk}"
    )
    
    # Wrap it in a Panel (Rich builds the perfect box automatically!)
    preview_box = Panel(
        match_details, 
        title="[bold yellow]🏆 MATCH PREVIEW 🏆[/bold yellow]", 
        expand=False,
        border_style="green"
    )
    
    # Print it to the terminal!
    console.print(preview_box)