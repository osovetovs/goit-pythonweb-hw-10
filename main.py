from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

from conf.db import Base, engine
from routes.auth import router as auth_router
from routes.contacts import router as contacts_router
from routes.users import router as users_router
from services.limiter import limiter
import models

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GOIT Python Web HW10",
    description="Contacts REST API with authentication and authorization",
    version="1.0.0",
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(contacts_router)
app.include_router(users_router)


@app.get("/")
def read_root():
    return {"message": "Contacts API is running"}