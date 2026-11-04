
import csv
from pathlib import Path
from rich.console import Console
from rich.table import Table

console = Console()

# Example soccer player data
players = [
    {
        "Player": "Lionel Messi",
        "Club": "Inter Miami",
        "Position": "Forward",
        "Ballon d'Or Rank": "1",
        "Market Value (EUR)": "60000000"
    },
    {
        "Player": "Robert Lewandowski",
        "Club": "Barcelona",
        "Position": "Forward",
        "Ballon d'Or Rank": "2",
        "Market Value (EUR)": "50000000"
    }
]


def show_players(records):
    table = Table(title="Soccer Player Collection")
    for field in records[0]:
        table.add_column(field)

    for player in records:
        table.add_row(*player.values())

    console.print(table)


console.print("\n[bold cyan]Welcome to the Soccer Player Data Collector![/bold cyan]")
console.print("Here are two example records:")
show_players(players)

# Collect two additional records
for number in range(2):
    while True:
        console.print(f"\n[bold yellow]Enter player {number + 1} of 2[/bold yellow]")

        player = {
            "Player": input("Player name: ").strip(),
            "Club": input("Club: ").strip(),
            "Position": input("Playing position: ").strip(),
            "Ballon d'Or Rank": input("Ballon d'Or ranking: ").strip(),
            "Market Value (EUR)": input("Estimated market value in euros: ").strip()
        }

        if not all(player.values()):
            console.print("[red]All fields are required. Please try again.[/red]")
            continue

        console.print("\n[bold]Review your entry:[/bold]")
        show_players([player])

        confirm = input("Is this information correct? (yes/no): ").strip().lower()

        if confirm in ("yes", "y"):
            players.append(player)
            console.print("[green]Player confirmed![/green]")
            break

        console.print("[yellow]Let's enter that player again.[/yellow]")

# Save only after confirmation
output_path = Path(__file__).resolve().parent / "soccer_players.csv"

with output_path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=players[0].keys())
    writer.writeheader()
    writer.writerows(players)

console.print("\n[bold green]All records saved successfully![/bold green]")
console.print(f"File location: [cyan]{output_path}[/cyan]")
