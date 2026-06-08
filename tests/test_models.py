from magical_world.models import SpellData, SpellAttributes

def test_spell_model_validation():
    data = {
        "id": "1",
        "type": "spell",
        "attributes": {
            "name": "Alohomora",
            "incantation": "Alohomora",
            "effect": "Opens locked objects"
        }
    }
    spell = SpellData.model_validate(data)
    assert spell.id == "1"
    assert spell.attributes.name == "Alohomora"
    assert spell.attributes.incantation == "Alohomora"
