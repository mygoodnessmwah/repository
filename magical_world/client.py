import httpx
from typing import List, Optional
from .models import SpellsResponse, CharactersResponse, SpellData, CharacterData

class PotterDBClient:
    BASE_URL = "https://api.potterdb.com/v1"

    def __init__(self):
        self.client = httpx.AsyncClient(base_url=self.BASE_URL, timeout=10.0)

    async def close(self):
        await self.client.aclose()

    async def get_spells(self, page_number: int = 1) -> List[SpellData]:
        params = {"page[number]": page_number}
        response = await self.client.get("/spells", params=params)
        response.raise_for_status()
        data = SpellsResponse.model_validate(response.json())
        return data.data

    async def get_spell(self, spell_id: str) -> Optional[SpellData]:
        response = await self.client.get(f"/spells/{spell_id}")
        if response.status_code == 404:
            return None
        response.raise_for_status()
        # The single object response might have a different structure, usually {"data": {...}}
        json_data = response.json()
        return SpellData.model_validate(json_data["data"])

    async def get_characters(self, page_number: int = 1) -> List[CharacterData]:
        params = {"page[number]": page_number}
        response = await self.client.get("/characters", params=params)
        response.raise_for_status()
        data = CharactersResponse.model_validate(response.json())
        return data.data

    async def get_character(self, character_id: str) -> Optional[CharacterData]:
        response = await self.client.get(f"/characters/{character_id}")
        if response.status_code == 404:
            return None
        response.raise_for_status()
        json_data = response.json()
        return CharacterData.model_validate(json_data["data"])
