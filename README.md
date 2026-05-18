# WealthLens 💰

A personal finance dashboard to track bank accounts, investments, cashflow, debts, and savings goals — all in one place.

## Tech Stack

| Layer | Tech |
|---|---|
| Frontend | React 18 + TypeScript + Vite + Tailwind CSS |
| State | Zustand |
| Charts | Recharts |
| Backend | FastAPI (Python 3.12) |
| Database | MySQL via SQLAlchemy |
| Auth | JWT (OAuth2 Bearer) |

## Project Structure

```
WealthLens/
├── backend/          # FastAPI REST API
│   ├── models/       # SQLAlchemy ORM models
│   ├── routers/      # Route handlers (auth, bank, investments, …)
│   ├── schemas/      # Pydantic request/response schemas
│   ├── services/     # Business logic layer
│   ├── config.py     # Settings loaded from .env
│   ├── database.py   # DB engine & session
│   ├── dependencies.py
│   ├── main.py       # App entry point
│   ├── requirements.txt
│   └── .env.example  # ← copy to .env and fill in secrets
└── wealthlens/       # React frontend
    ├── src/
    │   ├── api/      # Axios client & service functions
    │   ├── components/
    │   ├── pages/    # Dashboard, Bank, Investments, Cashflow, Debts, Goals
    │   ├── store/    # Zustand global state
    │   └── types/
    ├── index.html
    └── vite.config.ts
```

## Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/<your-username>/WealthLens.git
cd WealthLens
```

### 2. Backend setup

```bash
cd backend

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env — set DATABASE_URL and SECRET_KEY

# Run the API server (Swagger at http://localhost:8000/docs)
uvicorn main:app --reload --port 8000
```

### 3. Frontend setup

```bash
cd wealthlens
npm install
npm run dev     # Runs on http://localhost:5173
```

## API Overview

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Create account |
| POST | `/auth/login` | Get JWT token |
| GET | `/net-worth` | Aggregated financial snapshot |
| CRUD | `/bank/accounts` | Bank accounts |
| CRUD | `/investments/holdings` | Investment holdings |
| CRUD | `/cashflow/transactions` | Income & expenses |
| CRUD | `/debts` | Loans & EMIs |
| CRUD | `/goals` | Savings goals |

Full interactive docs: `http://localhost:8000/docs`

## Contributing

1. Create a branch: `git checkout -b feature/your-feature`
2. Commit your changes: `git commit -m "feat: describe your change"`
3. Push and open a Pull Request

## License

MIT
