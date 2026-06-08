import typer
import asyncio
from .client import PotterDBClient
from .db import init_db, SessionLocal, save_spell, save_character, get_all_spells, get_all_characters
from rich.console import Console
from rich.table import Table

app = typer.Typer()
console = Console()

@app.command()
def init():
    """Initialize the database."""
    init_db()
    console.print("[bold green]Database initialized.[/bold green]")

@app.command()
def sync_spells():
    """Fetch spells from API and save to database."""
    async def _sync():
        client = PotterDBClient()
        spells = await client.get_spells()
        db = SessionLocal()
        for spell in spells:
            save_spell(db, spell)
        db.close()
        await client.close()
        console.print(f"[bold blue]Synced {len(spells)} spells.[/bold blue]")

    asyncio.run(_sync())

@app.command()
def sync_characters():
    """Fetch characters from API and save to database."""
    async def _sync():
        client = PotterDBClient()
        characters = await client.get_characters()
        db = SessionLocal()
        for char in characters:
            save_character(db, char)
        db.close()
        await client.close()
        console.print(f"[bold magenta]Synced {len(characters)} characters.[/bold magenta]")

    asyncio.run(_sync())

@app.command()
def list_spells():
    """List spells from the database."""
    db = SessionLocal()
    spells = get_all_spells(db)
    db.close()

    table = Table(title="Magical Spells")
    table.add_column("Name", style="magenta")
    table.add_column("Incantation", style="cyan")
    table.add_column("Effect", style="yellow")

    for spell in spells:
        table.add_row(spell.name, spell.incantation or "N/A", spell.effect or "N/A")

    console.print(table)

@app.command()
def tui():
    """Launch the TUI."""
    from .tui import MagicalTUI
    app = MagicalTUI()
    app.run()

if __name__ == "__main__":
    app()
