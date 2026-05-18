import type {
  BankAccount, Transaction, Holding, NetWorthPoint,
  CashflowPoint, RecurringItem, Debt, DebtPayment, SavingsGoal, UserProfile
} from '../types';

export const user: UserProfile = {
  name: 'Pratham Shetty',
  email: 'pratham@wealthlens.in',
  initials: 'PS',
};

export const bankAccounts: BankAccount[] = [
  { id: 1, name: 'HDFC Savings', bank: 'HDFC Bank', type: 'Savings', balance: 428500, interestRate: '3.5%', accountNumber: 'XXXX-XXXX-4291', color: '#00b894' },
  { id: 2, name: 'ICICI Current', bank: 'ICICI Bank', type: 'Current', balance: 214000, interestRate: '0.4%', accountNumber: 'XXXX-XXXX-8817', color: '#a29bfe' },
  { id: 3, name: 'SBI Fixed Deposit', bank: 'SBI', type: 'FD', balance: 200000, interestRate: '6.5% p.a.', accountNumber: 'XXXX-XXXX-5503', color: '#fdcb6e' },
];

export const transactions: Transaction[] = [
  { id: 1,  date: '15 May', description: 'May Salary',         category: 'Income',        type: 'Credit', amount: 75000,  accountId: 1 },
  { id: 2,  date: '13 May', description: 'Amazon Shopping',    category: 'Shopping',      type: 'Debit',  amount: 3200,   accountId: 1 },
  { id: 3,  date: '10 May', description: 'Electricity Bill',   category: 'Utilities',     type: 'Debit',  amount: 1840,   accountId: 1 },
  { id: 4,  date: '08 May', description: 'Netflix',            category: 'Entertainment', type: 'Debit',  amount: 649,    accountId: 1 },
  { id: 5,  date: '05 May', description: 'Freelance Payment',  category: 'Income',        type: 'Credit', amount: 12000,  accountId: 1 },
  { id: 6,  date: '03 May', description: 'Grocery — BigBasket',category: 'Groceries',     type: 'Debit',  amount: 2100,   accountId: 1 },
  { id: 7,  date: '01 May', description: 'Mutual Fund SIP',    category: 'Investment',    type: 'Debit',  amount: 10000,  accountId: 1 },
  { id: 8,  date: '30 Apr', description: 'Rent Transfer',      category: 'Housing',       type: 'Debit',  amount: 18000,  accountId: 1 },
  { id: 9,  date: '28 Apr', description: 'Dividend Credit',    category: 'Investment',    type: 'Credit', amount: 1400,   accountId: 1 },
  { id: 10, date: '25 Apr', description: 'Restaurant',         category: 'Food',          type: 'Debit',  amount: 1200,   accountId: 1 },
  { id: 11, date: '20 Apr', description: 'HDFC Home Loan EMI', category: 'Loan',          type: 'Debit',  amount: 32000,  accountId: 1 },
  { id: 12, date: '15 May', description: 'Business Payment',   category: 'Business',      type: 'Credit', amount: 50000,  accountId: 2 },
  { id: 13, date: '14 May', description: 'Office Supplies',    category: 'Shopping',      type: 'Debit',  amount: 8500,   accountId: 2 },
  { id: 14, date: '10 May', description: 'Vendor Payment',     category: 'Business',      type: 'Debit',  amount: 22000,  accountId: 2 },
  { id: 15, date: '05 May', description: 'Client Invoice',     category: 'Income',        type: 'Credit', amount: 85000,  accountId: 2 },
  { id: 16, date: '01 Mar', description: 'FD Interest Payout', category: 'Income',        type: 'Credit', amount: 1083,   accountId: 3 },
  { id: 17, date: '01 Feb', description: 'FD Interest Payout', category: 'Income',        type: 'Credit', amount: 1083,   accountId: 3 },
];

export const holdings: Holding[] = [
  { id: 1, ticker: 'NIFTYBEES', name: 'Zerodha Nifty 50 ETF',       type: 'ETF',   quantity: 200,  avgBuyPrice: 195,  currentPrice: 218  },
  { id: 2, ticker: 'HDFCTOP100',name: 'HDFC Top 100 Fund',           type: 'MF',    quantity: 1000, avgBuyPrice: 610,  currentPrice: 685  },
  { id: 3, ticker: 'RELIANCE',  name: 'Reliance Industries',         type: 'Stock', quantity: 80,   avgBuyPrice: 2450, currentPrice: 2680 },
  { id: 4, ticker: 'TCS',       name: 'Tata Consultancy Services',   type: 'Stock', quantity: 20,   avgBuyPrice: 3480, currentPrice: 3820 },
  { id: 5, ticker: 'NIPPONLIQ', name: 'Nippon India Liquid ETF',     type: 'ETF',   quantity: 1500, avgBuyPrice: 167,  currentPrice: 174  },
  { id: 6, ticker: 'MIRAE',     name: 'Mirae Asset Large Cap Fund',  type: 'MF',    quantity: 500,  avgBuyPrice: 82,   currentPrice: 96   },
];

export const netWorthTrend: NetWorthPoint[] = [
  { month: 'Dec', value: 1960000 },
  { month: 'Jan', value: 2080000 },
  { month: 'Feb', value: 2180000 },
  { month: 'Mar', value: 2250000 },
  { month: 'Apr', value: 2361000 },
  { month: 'May', value: 2485000 },
];

export const cashflowData: CashflowPoint[] = [
  { month: 'Dec', income: 85000, expense: 62000 },
  { month: 'Jan', income: 87000, expense: 58000 },
  { month: 'Feb', income: 91000, expense: 71000 },
  { month: 'Mar', income: 88000, expense: 65000 },
  { month: 'Apr', income: 75000, expense: 55000 },
  { month: 'May', income: 87000, expense: 61000 },
];

export const cashflowMonths = [
  'December 2024','January 2025','February 2025',
  'March 2025','April 2025','May 2025',
];

export const recurringItems: RecurringItem[] = [
  { id: 1, name: 'Salary',            category: 'Income',      amount: 75000, frequency: 'Monthly',  type: 'income'  },
  { id: 2, name: 'Freelance',         category: 'Income',      amount: 12000, frequency: 'Variable', type: 'income'  },
  { id: 3, name: 'HDFC Loan EMI',     category: 'Loan',        amount: 32000, frequency: 'Monthly',  type: 'expense' },
  { id: 4, name: 'Mutual Fund SIP',   category: 'Investment',  amount: 10000, frequency: 'Monthly',  type: 'expense' },
  { id: 5, name: 'Rent',              category: 'Housing',     amount: 18000, frequency: 'Monthly',  type: 'expense' },
  { id: 6, name: 'Netflix',           category: 'Entertainment',amount: 649,  frequency: 'Monthly',  type: 'expense' },
  { id: 7, name: 'Gym Membership',    category: 'Healthcare',  amount: 2500,  frequency: 'Monthly',  type: 'expense' },
];

export const debts: Debt[] = [
  {
    id: 1, name: 'HDFC Home Loan', lender: 'HDFC Bank',  type: 'Home Loan',
    outstanding: 380000, emi: 32000, interestRate: 8.5,
    totalAmount: 500000, paidAmount: 120000, color: '#6c5ce7',
  },
  {
    id: 2, name: 'ICICI Personal Loan', lender: 'ICICI Bank', type: 'Personal Loan',
    outstanding: 80000, emi: 12000, interestRate: 13.5,
    totalAmount: 150000, paidAmount: 70000, color: '#fd79a8',
  },
];

export const debtPayments: DebtPayment[] = [
  { id: 1, date: '01 May 2025', description: 'HDFC Home Loan EMI',       amount: 32000, debtId: 1 },
  { id: 2, date: '05 May 2025', description: 'ICICI Personal Loan EMI',  amount: 12000, debtId: 2 },
  { id: 3, date: '01 Apr 2025', description: 'HDFC Home Loan EMI',       amount: 32000, debtId: 1 },
  { id: 4, date: '05 Apr 2025', description: 'ICICI Personal Loan EMI',  amount: 12000, debtId: 2 },
  { id: 5, date: '01 Mar 2025', description: 'HDFC Home Loan EMI',       amount: 32000, debtId: 1 },
];

export const savingsGoals: SavingsGoal[] = [
  { id: 1, icon: '🏠', name: 'Emergency Fund',   targetAmount: 300000, currentAmount: 210000, targetDate: 'Dec 2025' },
  { id: 2, icon: '✈️', name: 'Europe Trip',       targetAmount: 150000, currentAmount: 63000,  targetDate: 'Jun 2026' },
  { id: 3, icon: '💻', name: 'New Laptop',        targetAmount: 120000, currentAmount: 100000, targetDate: 'Aug 2025' },
  { id: 4, icon: '🚗', name: 'Car Down Payment',  targetAmount: 500000, currentAmount: 85000,  targetDate: 'Mar 2027' },
];

export const netWorth = 2485000;
export const netWorthChange = 124000;
export const netWorthChangePct = 5.2;
