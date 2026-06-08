import requests
import random
import argparse
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

API_URL = "https://wizard-world-api.herokuapp.com/Spells"

def fetch_spells():
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return None

def display_spell(spell):
    console = Console()

    title = Text(spell.get("name", "Unknown Spell"), style="bold magenta")
    incantation = spell.get("incantation")
    effect = spell.get("effect", "Unknown effect")
    spell_type = spell.get("type", "Unknown type")

    content = Text()
    if incantation:
        content.append("Incantation: ", style="bold cyan")
        content.append(f"{incantation}\n", style="italic")

    content.append("Type: ", style="bold green")
    content.append(f"{spell_type}\n")

    content.append("Effect: ", style="bold yellow")
    content.append(effect)

    panel = Panel(content, title=title, expand=False, border_style="blue")
    console.print(panel)

def main():
    parser = argparse.ArgumentParser(description="Magical Spellbook")
    parser.add_argument("--random", action="store_true", help="Display a random spell")
    args = parser.parse_args()

    spells = fetch_spells()
    if not spells:
        print("Failed to fetch spells from the Wizard World API.")
        return

    # Default behavior is to show a random spell
    spell = random.choice(spells)
    display_spell(spell)

if __name__ == "__main__":
    main()
