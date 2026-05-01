from fastapi import APIRouter, FastAPI
from fastapi.middleware.cors import CORSMiddleware


FRONTEND_ORIGIN = "http://localhost:3000"

app = FastAPI(title="Agentraxis TODO API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_ORIGIN],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

router = APIRouter()


@app.get("/")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(router)
