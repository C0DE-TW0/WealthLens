import api from './client'

// Auth
export const login = (email: string, password: string) =>
  api.post('/auth/login', { email, password })

export const register = (email: string, full_name: string, password: string) =>
  api.post('/auth/register', { email, full_name, password })

// Bank
export const getBankAccounts = () => api.get('/bank/accounts')
export const createBankAccount = (data: object) => api.post('/bank/accounts', data)
export const getTransactions = (accountId: number) =>
  api.get(`/bank/accounts/${accountId}/transactions`)

// Investments
export const getHoldings = () => api.get('/investments/holdings')

// Cashflow
export const getCashflow = () => api.get('/cashflow/summary')
export const getRecurringItems = () => api.get('/cashflow/recurring')

// Debts
export const getDebts = () => api.get('/debts')

// Goals
export const getGoals = () => api.get('/goals')

// Net Worth
export const getNetWorth = () => api.get('/net-worth')