import type { TransactionCategory } from '../types';
import type { CSSProperties } from 'react';

export const inr = (n: number): string =>
  new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR', maximumFractionDigits: 0 }).format(n);

export const card: CSSProperties = {
  background: 'var(--card)',
  border: '1px solid var(--border)',
  borderRadius: 12,
  padding: '18px',
};

export const lbl: React.CSSProperties = {
  fontSize: 10,
  color: 'var(--muted)',
  textTransform: 'uppercase',
  letterSpacing: '0.08em',
  marginBottom: 4,
};

export const mono: React.CSSProperties = {
  fontFamily: "'DM Mono', 'Courier New', monospace",
};

export function chip(positive: boolean): CSSProperties {
  return {
    display: 'inline-flex', alignItems: 'center', gap: 3,
    fontSize: 10, fontWeight: 500, padding: '2px 8px', borderRadius: 4,
    background: positive ? 'rgba(85,239,196,0.12)' : 'rgba(255,118,117,0.12)',
    color: positive ? 'var(--credit)' : 'var(--debit)',
  };
}

export function pill(credit: boolean): CSSProperties {
  return {
    fontSize: 10, fontWeight: 600, padding: '2px 8px', borderRadius: 4,
    background: credit ? 'rgba(85,239,196,0.10)' : 'rgba(255,118,117,0.10)',
    color: credit ? 'var(--credit)' : 'var(--debit)',
  };
}

export const catColors: Record<TransactionCategory, string> = {
  Income: '#00b894', Shopping: '#74b9ff', Utilities: '#a29bfe',
  Entertainment: '#fd79a8', Groceries: '#fdcb6e', Investment: '#00cec9',
  Housing: '#e17055', Food: '#fab1a0', Business: '#6c5ce7',
  Loan: '#ff7675', Healthcare: '#55efc4', Transport: '#81ecec',
};

export function CategoryDot({ cat }: { cat: TransactionCategory }) {
  return (
    <span style={{
      width: 7, height: 7, borderRadius: '50%',
      background: catColors[cat] || 'var(--muted)',
      display: 'inline-block', flexShrink: 0,
    }} />
  );
}

export function ProgressBar({ pct, color }: { pct: number; color?: string }) {
  return (
    <div style={{ height: 5, background: 'rgba(255,255,255,0.07)', borderRadius: 3, overflow: 'hidden' }}>
      <div style={{
        height: '100%', width: `${Math.min(pct, 100)}%`,
        background: pct >= 80 ? 'var(--green)' : (color || 'var(--acc)'),
        borderRadius: 3, transition: 'width 0.4s ease',
      }} />
    </div>
  );
}

export const tooltipStyle = {
  contentStyle: {
    background: 'var(--el)', border: '1px solid var(--border)',
    borderRadius: 8, color: '#fff', fontSize: 10, padding: '6px 10px',
  },
  labelStyle: { color: 'var(--muted)', marginBottom: 3 },
};
