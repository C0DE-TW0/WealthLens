import { create } from 'zustand'
import * as services from '../api/services'

interface Transaction {
  id: string
  description: string
  category: string
  date: string
  type: 'Credit' | 'Debit'
  amount: number
  accountId?: number
}

interface RecurringItem {
  id: string
  name: string
  type: 'income' | 'expense'
  category: string
  frequency: string
  amount: number
}

interface DebtPayment {
  id: string
  debtId: string
  description: string
  date: string
  amount: number
}

interface WealthStore {
  bankAccounts: any[]
  holdings: any[]
  debts: any[]
  savingsGoals: any[]
  transactions: Transaction[]
  debtPayments: DebtPayment[]
  recurringItems: RecurringItem[]
  netWorth: number
  netWorthChange: number
  netWorthChangePct: number
  netWorthTrend: { month: string; value: number }[]
  cashflowData: { month: string; income: number; expense: number }[]
  cashflowMonths: string[]
  selectedMonthIndex: number
  selectedAccountId: string | null
  isLoading: boolean
  fetchAll: () => Promise<void>
  getRecentTransactions: (limit: number) => Transaction[]
  getTransactionsByAccount: (accountId: string | null) => Transaction[]
  setSelectedAccount: (accountId: string) => void
  setSelectedMonthIndex: (index: number) => void
  totalBankBalance: () => number
  totalCurrentValue: () => number
  totalDebt: () => number
  totalGoalsSaved: () => number
}

export const useWealthStore = create<WealthStore>((set, get) => ({
  bankAccounts: [
    { id: 'acc1', name: 'Savings Account', bank: 'HDFC', type: 'Savings', balance: 450000, color: '#6c5ce7', interestRate: '3.5%' },
    { id: 'acc2', name: 'Current Account', bank: 'ICICI', type: 'Current', balance: 120000, color: '#00b894', interestRate: '0%' },
    { id: 'acc3', name: 'Emergency Fund', bank: 'Axis', type: 'Savings', balance: 200000, color: '#ff7675', interestRate: '4.0%' },
  ],
  holdings: [],
  debts: [
    { id: 'd1', name: 'Home Loan', lender: 'SBI', type: 'Mortgage', outstanding: 2500000, emi: 35000, totalAmount: 3000000, paidAmount: 500000, interestRate: 6.5, color: '#a29bfe' },
    { id: 'd2', name: 'Car Loan', lender: 'ICICI', type: 'Auto', outstanding: 450000, emi: 12000, totalAmount: 800000, paidAmount: 350000, interestRate: 9.0, color: '#fd79a8' },
  ],
  savingsGoals: [
    { id: 'g1', name: 'Vacation', saved_amount: 80000, target: 200000 },
    { id: 'g2', name: 'Wedding', saved_amount: 300000, target: 1000000 },
  ],
  transactions: [
    { id: 't1', description: 'Salary', category: 'Income', date: '2024-06-01', type: 'Credit', amount: 150000, accountId: 1 },
    { id: 't2', description: 'Groceries', category: 'Food', date: '2024-06-02', type: 'Debit', amount: 5000, accountId: 1 },
    { id: 't3', description: 'Electricity Bill', category: 'Utilities', date: '2024-06-03', type: 'Debit', amount: 2500, accountId: 1 },
    { id: 't4', description: 'Freelance Income', category: 'Income', date: '2024-06-04', type: 'Credit', amount: 25000, accountId: 1 },
    { id: 't5', description: 'Restaurant', category: 'Food', date: '2024-06-05', type: 'Debit', amount: 1200, accountId: 1 },
  ],
  debtPayments: [
    { id: 'p1', debtId: 'd1', description: 'Monthly EMI', date: '2024-06-01', amount: 35000 },
    { id: 'p2', debtId: 'd2', description: 'Monthly EMI', date: '2024-06-01', amount: 12000 },
  ],
  recurringItems: [
    { id: 'r1', name: 'Salary', type: 'income', category: 'Employment', frequency: 'Monthly', amount: 150000 },
    { id: 'r2', name: 'Freelance', type: 'income', category: 'Side Gig', frequency: 'Bi-weekly', amount: 25000 },
    { id: 'r3', name: 'Rent', type: 'expense', category: 'Housing', frequency: 'Monthly', amount: 30000 },
    { id: 'r4', name: 'Utilities', type: 'expense', category: 'Bills', frequency: 'Monthly', amount: 8000 },
  ],
  netWorth: 1215000,
  netWorthChange: 45000,
  netWorthChangePct: 3.8,
  netWorthTrend: [
    { month: 'Jan', value: 950000 },
    { month: 'Feb', value: 985000 },
    { month: 'Mar', value: 1050000 },
    { month: 'Apr', value: 1100000 },
    { month: 'May', value: 1170000 },
    { month: 'Jun', value: 1215000 },
  ],
  cashflowData: [
    { month: 'Jan', income: 150000, expense: 95000 },
    { month: 'Feb', income: 155000, expense: 98000 },
    { month: 'Mar', income: 160000, expense: 102000 },
    { month: 'Apr', income: 158000, expense: 100000 },
    { month: 'May', income: 165000, expense: 105000 },
    { month: 'Jun', income: 170000, expense: 108000 },
  ],
  cashflowMonths: ['January', 'February', 'March', 'April', 'May', 'June'],
  selectedMonthIndex: 5,
  selectedAccountId: 'acc1',
  isLoading: false,

  fetchAll: async () => {
    set({ isLoading: true })
    try {
      const [accounts, holdings, debts, goals, netWorth] = await Promise.all([
        services.getBankAccounts(),
        services.getHoldings(),
        services.getDebts(),
        services.getGoals(),
        services.getNetWorth(),
      ])
      set({
        bankAccounts: accounts.data,
        holdings: holdings.data,
        debts: debts.data,
        savingsGoals: goals.data,
        netWorth: netWorth.data.net_worth,
        netWorthChange: netWorth.data.net_worth_change || 0,
        netWorthChangePct: netWorth.data.net_worth_change_pct || 0,
        isLoading: false,
      })
    } catch {
      set({ isLoading: false })
    }
  },

  getRecentTransactions: (limit: number) => get().transactions.slice(0, limit),
  getTransactionsByAccount: (accountId: string | null) => {
    if (!accountId) return get().transactions
    return get().transactions.filter(t => t.accountId?.toString() === accountId.split('').pop())
  },
  setSelectedAccount: (accountId: string) => set({ selectedAccountId: accountId }),
  setSelectedMonthIndex: (index: number) => set({ selectedMonthIndex: index }),
  totalBankBalance: () => get().bankAccounts.reduce((s, a) => s + (a.balance || 0), 0),
  totalCurrentValue: () => get().holdings.reduce((s, h) => s + (h.current_value || 0), 0),
  totalDebt: () => get().debts.reduce((s, d) => s + (d.outstanding || 0), 0),
  totalGoalsSaved: () => get().savingsGoals.reduce((s, g) => s + (g.saved_amount || 0), 0),
}))