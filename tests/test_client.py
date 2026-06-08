import pytest
from magical_world.client import PotterDBClient
from magical_world.models import SpellData, CharacterData

@pytest.mark.asyncio
async def test_get_spells():
    client = PotterDBClient()
    try:
        spells = await client.get_spells()
        assert isinstance(spells, list)
        if len(spells) > 0:
            assert isinstance(spells[0], SpellData)
    finally:
        await client.close()

@pytest.mark.asyncio
async def test_get_characters():
    client = PotterDBClient()
    try:
        characters = await client.get_characters()
        assert isinstance(characters, list)
        if len(characters) > 0:
            assert isinstance(characters[0], CharacterData)
    finally:
        await client.close()
