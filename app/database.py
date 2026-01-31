from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# ⚠️ Reemplazá con TUS datos reales
DATABASE_URL = "mysql+pymysql://root:@localhost:3306/bartender_db"

engine = create_engine(
    DATABASE_URL,
    echo=True  # muestra las consultas SQL (muy útil para aprender)
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()