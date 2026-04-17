from fastapi import FastAPI
from .database import engine
from .models import Base
from app.routes import users, auth, posts

Base.metadata.create_all(bind=engine)

app = FastAPI()

# Include routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(posts.router)

# from fastapi import FastAPI

# app = FastAPI()


# @app.get("/")
# def main():
#     return {"message": "Hello World"}
