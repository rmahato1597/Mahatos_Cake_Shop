from fastapi import FastAPI
from app.api.v1 import auth, products
from app.db.session import engine
from app.db.base import Base

app = FastAPI(title="Mahato's Cake Shop - API (dev)")


@app.on_event("startup")
def on_startup():
    # For dev convenience create tables automatically (use alembic in prod)
    Base.metadata.create_all(bind=engine)


app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(products.router, prefix="/api/v1/products", tags=["products"])
