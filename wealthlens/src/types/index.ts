export interface BankAccount {
  id: number;
  name: string;
  bank: string;
  type: 'Savings' | 'Current' | 'FD';
  balance: number;
  interestRate: string;
  accountNumber: string;
  color: string;
}

export interface Transaction {
  id: number;
  date: string;
  description: string;
  category: TransactionCategory;
  type: 'Credit' | 'Debit';
  amount: number;
  accountId: number;
}

export type TransactionCategory =
  | 'Income' | 'Shopping' | 'Utilities' | 'Entertainment'
  | 'Groceries' | 'Investment' | 'Housing' | 'Food'
  | 'Business' | 'Loan' | 'Healthcare' | 'Transport';

export interface Holding {
  id: number;
  ticker: string;
  name: string;
  type: 'Stock' | 'MF' | 'ETF';
  quantity: number;
  avgBuyPrice: number;
  currentPrice: number;
}

export interface NetWorthPoint { month: string; value: number; }
export interface CashflowPoint { month: string; income: number; expense: number; }

export interface RecurringItem {
  id: number;
  name: string;
  category: string;
  amount: number;
  frequency: string;
  type: 'income' | 'expense';
}

export interface Debt {
  id: number;
  name: string;
  lender: string;
  type: 'Home Loan' | 'Personal Loan' | 'Car Loan' | 'Education Loan' | 'Credit Card';
  outstanding: number;
  emi: number;
  interestRate: number;
  totalAmount: number;
  paidAmount: number;
  color: string;
}

export interface DebtPayment {
  id: number;
  date: string;
  description: string;
  amount: number;
  debtId: number;
}

export interface SavingsGoal {
  id: number;
  icon: string;
  name: string;
  targetAmount: number;
  currentAmount: number;
  targetDate: string;
}

export interface UserProfile {
  name: string;
  email: string;
  initials: string;
}
