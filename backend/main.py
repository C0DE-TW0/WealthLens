"""
main.py
───────
WealthLens — FastAPI application entry point.

Assembles the application by:
  1. Creating the FastAPI instance with metadata for OpenAPI docs.
  2. Registering CORS middleware.
  3. Including all feature routers with their URL prefixes.
  4. Exposing a health-check endpoint.

Run locally with:
    uvicorn main:app --reload --port 8000

Swagger UI available at: http://localhost:8000/docs
ReDoc available at:       http://localhost:8000/redoc
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import auth, bank, cashflow, debts, goals, investments, net_worth

# ── Application instance ──────────────────────────────────────────────────────

app = FastAPI(
    title="WealthLens API",
    description=(
        "Personal Asset Management Dashboard — "
        "track bank accounts, investments, cashflow, debts, and goals."
    ),
    version="1.0.0",
    # Separate auth routes from protected ones in Swagger UI.
    openapi_tags=[
        {"name": "Auth",        "description": "Register & login"},
        {"name": "Net Worth",   "description": "Aggregated financial snapshot"},
        {"name": "Bank",        "description": "Bank accounts and transactions"},
        {"name": "Investments", "description": "Holdings, P&L, price updates"},
        {"name": "Cashflow",    "description": "Recurring items, transactions, summary"},
        {"name": "Debts",       "description": "Loans, EMIs, and repayments"},
        {"name": "Goals",       "description": "Savings goals and contributions"},
    ],
)

# ── CORS middleware ───────────────────────────────────────────────────────────
# Allows the React Vite dev server (localhost:5173) to call this API.
# In production, replace the wildcard with your actual frontend domain.

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],   # React Vite dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers ───────────────────────────────────────────────────────────────────
# Each router manages its own URL prefix (defined inside the router file).

app.include_router(auth.router)
app.include_router(net_worth.router)
app.include_router(bank.router)
app.include_router(investments.router)
app.include_router(cashflow.router)
app.include_router(debts.router)
app.include_router(goals.router)


# ── Health check ──────────────────────────────────────────────────────────────

@app.get("/health", tags=["Health"], include_in_schema=False)
def health_check():
    """Simple liveness probe — returns 200 OK when the server is up."""
    return {"status": "ok", "service": "wealthlens-api"}
