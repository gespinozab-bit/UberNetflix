import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Response
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest

from simulator import get_current_system, select_system, simulate_current_system


async def generate_events_every_second() -> None:
    while True:
        simulate_current_system()
        await asyncio.sleep(1)


@asynccontextmanager
async def lifespan(app: FastAPI):
    background_task = asyncio.create_task(generate_events_every_second())
    try:
        yield
    finally:
        background_task.cancel()
        try:
            await background_task
        except asyncio.CancelledError:
            pass


app = FastAPI(
    title="Monitoreo Uber Netflix",
    description="API de simulacion de metricas para Uber y Netflix con Prometheus.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "status": "running",
        "message": "Sistema de monitoreo activo.",
        "current_system": get_current_system(),
        "metrics_endpoint": "/metrics",
    }


@app.post("/select-system/{system}")
def select_monitoring_system(system: str) -> dict[str, str]:
    try:
        return select_system(system)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@app.get("/current-system")
def current_monitoring_system() -> dict[str, str]:
    return {"current_system": get_current_system()}


@app.post("/simulate")
def simulate() -> dict:
    return simulate_current_system()


@app.get("/metrics")
def metrics() -> Response:
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
