# WealthLens — Personal Asset Management Dashboard

A dark, data-rich FinTech dashboard built with React + TypeScript + Vite.

## Stack
- **React 18** + **TypeScript**
- **Vite** (dev server + bundler)
- **React Router v6** (client-side routing)
- **Recharts** (charts)
- **Zustand** (global state)
- **Lucide React** (icons)
- **DM Sans** + **DM Mono** (Google Fonts)

## Quick Start

```bash
npm install
npm run dev
```

Open [http://localhost:5173](http://localhost:5173)

## Pages
| Route | Page |
|-------|------|
| `/dashboard` | Net Worth overview, trend charts, recent transactions |
| `/bank` | Bank accounts with account switching & transaction table |
| `/investments` | Holdings table with P&L, donut allocation chart |
| `/cashflow` | Month-by-month income/expense with recurring items |
| `/debts` | Loan tracker with progress bars & EMI log |
| `/goals` | Savings goals grid with progress indicators |

## Project Structure
```
src/
├── components/
│   ├── layout/       # Sidebar, TopBar, Layout wrapper
│   └── shared.tsx    # Reusable styles, formatters, components
├── data/
│   └── mockData.ts   # All mock data (Arjun Mehta / Pratham Shetty persona)
├── pages/            # One file per route
├── store/
│   └── useWealthStore.ts  # Zustand store with typed slices
├── types/
│   └── index.ts      # All TypeScript interfaces
├── App.tsx           # Router setup
├── main.tsx          # Entry point
└── index.css         # Global CSS variables & resets
```

## Connecting to a Real Backend
Replace `src/data/mockData.ts` imports in `useWealthStore.ts` with API calls to your FastAPI backend. All interfaces in `src/types/index.ts` match the data shapes needed.

## Design System
- Background: `#0d0f14` (base), `#151821` (cards)
- Accent: `#6c5ce7` (purple)
- Credits: `#55efc4` (green), Debits: `#ff7675` (red)
- Fonts: DM Sans (UI) + DM Mono (numbers)
