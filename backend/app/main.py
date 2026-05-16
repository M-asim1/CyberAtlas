from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import auth, assets, scans, vulnerabilities, reports, alerts, ai

app = FastAPI(
    title="ReconSphere API",
    description="Defensive Asset Intelligence Platform",
    version="1.0.0",
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict to frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(assets.router, prefix="/assets", tags=["Assets"])
app.include_router(scans.router, prefix="/scans", tags=["Scans"])
app.include_router(vulnerabilities.router, prefix="/vulnerabilities", tags=["Vulnerabilities"])
app.include_router(reports.router, prefix="/reports", tags=["Reports"])
app.include_router(alerts.router, prefix="/alerts", tags=["Alerts"])
app.include_router(ai.router, prefix="/ai", tags=["AI"])

@app.get("/")
async def root():
    return {"message": "Welcome to ReconSphere API"}
