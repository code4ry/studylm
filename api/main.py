import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import psycopg

load_dotenv()
app = FastAPI()

# set up CORS
origins = [
    'http://localhost',
    'http://localhost:8000',
    'http://127.0.0.1:8000',
    'http://localhost:5173'
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
async def root():
    return {"message": "Hello World!"}

@app.get("/health")
async def get_health():
    return {"health": "ok"}

@app.get("/sources")
async def get_sources():
    with psycopg.connect(os.getenv("DATABASE_URL")) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT name, status FROM sources")
            return {"message": str(cur.fetchall())}

    return {"message": "Failed to connect to database"}

    