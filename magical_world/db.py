from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from .models import Base, DBSpell, DBCharacter, SpellData, CharacterData

DATABASE_URL = "sqlite:///magical_world.db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def save_spell(db: Session, spell: SpellData):
    db_spell = DBSpell(
        id=spell.id,
        name=spell.attributes.name,
        incantation=spell.attributes.incantation,
        effect=spell.attributes.effect,
        category=spell.attributes.category,
        light=spell.attributes.light,
        image=spell.attributes.image
    )
    db.merge(db_spell)
    db.commit()

def save_character(db: Session, character: CharacterData):
    db_character = DBCharacter(
        id=character.id,
        name=character.attributes.name,
        born=character.attributes.born,
        died=character.attributes.died,
        species=character.attributes.species,
        patronus=character.attributes.patronus,
        image=character.attributes.image
    )
    db.merge(db_character)
    db.commit()

def get_all_spells(db: Session):
    return db.query(DBSpell).all()

def get_all_characters(db: Session):
    return db.query(DBCharacter).all()
