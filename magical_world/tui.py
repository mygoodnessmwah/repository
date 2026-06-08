from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, ListView, ListItem, Label, Static
from textual.containers import Container, Vertical
from .client import PotterDBClient
import asyncio

class MagicalTUI(App):
    CSS = """
    ListView {
        width: 30%;
        height: 100%;
        border: solid green;
    }
    #details {
        width: 70%;
        height: 100%;
        border: solid blue;
        padding: 1;
    }
    """

    BINDINGS = [("q", "quit", "Quit"), ("s", "fetch_spells", "Spells"), ("c", "fetch_characters", "Characters")]

    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(
            ListView(id="list_view"),
            Vertical(Static("Select an item to see details", id="details"), id="details_container"),
            id="main_container"
        )
        yield Footer()

    async def on_mount(self) -> None:
        self.client = PotterDBClient()
        await self.action_fetch_spells()

    async def action_fetch_spells(self) -> None:
        spells = await self.client.get_spells()
        list_view = self.query_one("#list_view", ListView)
        await list_view.clear()
        for spell in spells:
            item = ListItem(Label(spell.attributes.name))
            item.data = spell
            list_view.append(item)

    async def action_fetch_characters(self) -> None:
        characters = await self.client.get_characters()
        list_view = self.query_one("#list_view", ListView)
        await list_view.clear()
        for char in characters:
            item = ListItem(Label(char.attributes.name))
            item.data = char
            list_view.append(item)

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        data = event.item.data
        details = self.query_one("#details", Static)
        if hasattr(data.attributes, "effect"):  # Spell
            text = f"Name: {data.attributes.name}\nIncantation: {data.attributes.incantation}\nEffect: {data.attributes.effect}"
        else:  # Character
            text = f"Name: {data.attributes.name}\nBorn: {data.attributes.born}\nPatronus: {data.attributes.patronus}"
        details.update(text)

    async def on_unmount(self) -> None:
        await self.client.close()

if __name__ == "__main__":
    app = MagicalTUI()
    app.run()
