from fastapi import FastAPI
from app.database import Base, engine
from app.routers import cocteles_router,ingredientes_router,vasos_router,herramientas_router


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bartender API 🍸")

app.include_router(cocteles_router.router)
app.include_router(ingredientes_router.router)
app.include_router(vasos_router.router)
app.include_router(herramientas_router.router)
