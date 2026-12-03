from fastapi import FastAPI

app = FastAPI(
    title="Monomer Hackathon API",
    description="A sample FastAPI service.",
)


@app.get("/")
async def read_root() -> dict[str, str]:
    return {"message": "Hello from FastAPI"}


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
