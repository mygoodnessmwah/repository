from typing import List, Optional
from pydantic import BaseModel, Field
from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

# Pydantic Models for API Data
class SpellAttributes(BaseModel):
    name: str
    incantation: Optional[str] = None
    effect: Optional[str] = None
    category: Optional[str] = None
    light: Optional[str] = None
    hand: Optional[str] = None
    creator: Optional[str] = None
    wiki: Optional[str] = None
    image: Optional[str] = None

class SpellData(BaseModel):
    id: str
    type: str
    attributes: SpellAttributes

class SpellsResponse(BaseModel):
    data: List[SpellData]
    links: Optional[dict] = None
    meta: Optional[dict] = None

class CharacterAttributes(BaseModel):
    name: str
    born: Optional[str] = None
    died: Optional[str] = None
    gender: Optional[str] = None
    species: Optional[str] = None
    height: Optional[str] = None
    weight: Optional[str] = None
    hair_color: Optional[str] = None
    eye_color: Optional[str] = None
    skin_color: Optional[str] = None
    blood_status: Optional[str] = None
    marital_status: Optional[str] = None
    nationality: Optional[str] = None
    animagus: Optional[str] = None
    boggart: Optional[str] = None
    patronus: Optional[str] = None
    alias: Optional[List[str]] = None
    family_members: Optional[List[str]] = None
    jobs: Optional[List[str]] = None
    romances: Optional[List[str]] = None
    titles: Optional[List[str]] = None
    wands: Optional[List[str]] = None
    image: Optional[str] = None
    wiki: Optional[str] = None

class CharacterData(BaseModel):
    id: str
    type: str
    attributes: CharacterAttributes

class CharactersResponse(BaseModel):
    data: List[CharacterData]
    links: Optional[dict] = None
    meta: Optional[dict] = None

# SQLAlchemy Models for Database
class DBSpell(Base):
    __tablename__ = "spells"
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    incantation = Column(String)
    effect = Column(Text)
    category = Column(String)
    light = Column(String)
    image = Column(String)

class DBCharacter(Base):
    __tablename__ = "characters"
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    born = Column(String)
    died = Column(String)
    species = Column(String)
    patronus = Column(String)
    image = Column(String)
