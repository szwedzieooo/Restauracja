import uvicorn
import nest_asyncio
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from urllib.parse import quote_plus
from pydantic import BaseModel

# Pozwala na działanie w środowiskach interaktywnych
nest_asyncio.apply()

# ==========================================
# KONFIGURACJA BAZY
# ==========================================
MOJE_HASLO = "1234"
DB_NAME = "Restauracja" # Upewnij się, że ta baza istnieje w PostgreSQL!

try:
    haslo_encoded = quote_plus(MOJE_HASLO)
    DATABASE_URL = f"postgresql://postgres:{haslo_encoded}@localhost:5432/{DB_NAME}"
    
    # echo=True pozwoli Ci widzieć w konsoli, co Python robi w bazie
    engine = create_engine(DATABASE_URL, echo=False) 
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base = declarative_base()
except Exception as e:
    print(f"❌ BŁĄD KONFIGURACJI BAZY: {e}")

# ==========================================
# MODELE I SCHEMATY
# ==========================================
class Danie(Base):
    __tablename__ = "dania"
    id = Column(Integer, primary_key=True, index=True)
    nazwa = Column(String, nullable=False)
    cena = Column(Float, nullable=False)

class DanieSchema(BaseModel):
    nazwa: str
    cena: float

    class Config:
        from_attributes = True

# ==========================================
# INICJALIZACJA APKI
# ==========================================
app = FastAPI(title="Menu Restauracji API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Zależność do bazy danych
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ==========================================
# ENDPOINTY (CRUD)
# ==========================================

@app.get("/menu")
def pokaz_menu(db: Session = Depends(get_db)):
    return db.query(Danie).all()

@app.post("/danie", response_model=DanieSchema)
def dodaj_danie(danie: DanieSchema, db: Session = Depends(get_db)):
    nowe = Danie(nazwa=danie.nazwa, cena=danie.cena)
    db.add(nowe)
    db.commit()
    db.refresh(nowe)
    return nowe

@app.put("/danie/{danie_id}")
def edytuj_danie(danie_id: int, dane_nowe: DanieSchema, db: Session = Depends(get_db)):
    stare = db.query(Danie).filter(Danie.id == danie_id).first()
    if not stare:
        raise HTTPException(status_code=404, detail="Nie znaleziono dania")
    
    stare.nazwa = dane_nowe.nazwa
    stare.cena = dane_nowe.cena
    db.commit()
    db.refresh(stare)
    return stare

@app.delete("/danie/{danie_id}")
def usun_danie(danie_id: int, db: Session = Depends(get_db)):
    danie = db.query(Danie).filter(Danie.id == danie_id).first()
    if not danie:
        raise HTTPException(status_code=404, detail="Nie znaleziono dania")
    db.delete(danie)
    db.commit()
    return {"message": f"Danie o id {danie_id} zostało usunięte"}

# ==========================================
# START SERWERA
# ==========================================
@app.get("/")
def strona_glowna():
    return {
        "wiadomosc": "Witaj w API Restauracji!",
        "dokumentacja": "http://127.0.0.1:8000/docs",
        "menu": "http://127.0.0.1:8000/menu"
    }

if __name__ == "__main__":
    print("⏳ Inicjalizacja bazy danych...")
    try:
        # To stworzy tabelę 'dania' automatycznie przy starcie!
        Base.metadata.create_all(bind=engine)
        print("✅ Baza gotowa.")
    except Exception as e:
        print(f"❌ Nie udało się połączyć z PostgreSQL: {e}")
        print("Upewnij się, że PostgreSQL jest włączony i baza 'Restauracja' istnieje.")

    print("🚀 Start serwera na http://127.0.0.1:8000")
    # Używamy uvicorn.run zamiast ręcznej pętli dla stabilności
    uvicorn.run(app, host="127.0.0.1", port=8000)