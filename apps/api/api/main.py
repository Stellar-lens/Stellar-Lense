"""FastAPI entry point for the StellarLense public REST API."""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from api.config import cors_allowed_origins
from api.routes import alerts, assets, market, meta, scores
from api.storage import NoDataYet

app = FastAPI(
    title="StellarLense API",
    description=(
        "Exploratory trading-pattern analysis for the Stellar DEX. "
        "Exposes StellarLense Risk Scores, alerts, and asset risk rankings."
    ),
    version="0.2.0",
)

# Public read-only API consumed directly from the browser by apps/web (and
# any other dashboard) — no cookies/auth headers involved, so a permissive
# *method* list is fine, but the origin list is still explicit and
# environment-driven (CORS_ALLOWED_ORIGINS — see api/config.py) rather than
# hardcoded, so a real deployment can restrict it to apps/web's actual
# domain instead of local dev ports.
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_allowed_origins(),
    allow_methods=["GET"],
    allow_headers=["*"],
)

app.include_router(scores.router)
app.include_router(alerts.router)
app.include_router(assets.router)
app.include_router(market.router)
app.include_router(meta.router)


for route in (scores, alerts, assets, market, meta):
    app.include_router(route.router, prefix="/v1")


@app.get("/v1/health", tags=["health"])
def readiness():
    from api.storage import backend
    info = backend().meta()
    if info["mode"] == "live" and info["notice"]:
        raise NoDataYet(info["notice"])
    return {"status": "ok", "mode": info["mode"]}


@app.exception_handler(NoDataYet)
def no_data_yet(_request: Request, exc: NoDataYet) -> JSONResponse:
    return JSONResponse(status_code=503, content={"detail": str(exc)})


@app.get("/health", tags=["health"])
def health() -> dict:
    return {"status": "ok"}
