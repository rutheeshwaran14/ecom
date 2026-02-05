from fastapi import FastAPI
from web.database import engine, Base

from web.models.user import User
from web.models import product as product_model   # 👈 alias model

from web.routes import auth
from web.routes import product as product_router  # 👈 alias router


app = FastAPI(title="E-commerce API")

# create all tables
Base.metadata.create_all(bind=engine)

# include routers
app.include_router(auth.router)
app.include_router(product_router.router)


@app.get("/")
def root():
    return {"message": "E-commerce API is running"}
