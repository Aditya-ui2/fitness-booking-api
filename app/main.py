from fastapi import FastAPI
from app.database import Base, engine
from app.routes import users, classes, bookings

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(users.router)
app.include_router(classes.router)
app.include_router(bookings.router)