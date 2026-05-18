import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';
import { ChevronLeft, ChevronRight } from 'lucide-react';
import { useWealthStore } from '../store/useWealthStore';
import { inr, card, lbl, mono, tooltipStyle } from '../components/shared';

export default function Cashflow() {
  const store = useWealthStore();
  const { cashflowData, cashflowMonths, selectedMonthIndex, setSelectedMonthIndex, recurringItems, transactions } = store;
  const cur = cashflowData[selectedMonthIndex];
  const savings = cur.income - cur.expense;

  const allTxns = transactions.filter(t => t.accountId === 1).slice(0, 10);

  return (
    <div style={{ padding: 20, display: 'flex', flexDirection: 'column', gap: 16 }}>
      <h1 style={{ fontSize: 16, fontWeight: 700, color: 'var(--white)', margin: 0 }}>Monthly Cashflow</h1>

      {/* Month Selector */}
      <div style={{ ...card, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 20 }}>
        <button
          onClick={() => setSelectedMonthIndex(Math.max(0, selectedMonthIndex - 1))}
          disabled={selectedMonthIndex === 0}
          style={{ background: 'none', border: 'none', color: selectedMonthIndex === 0 ? 'var(--border)' : 'var(--muted)', cursor: 'pointer', padding: '2px 6px' }}
        ><ChevronLeft size={18} /></button>
        <span style={{ fontSize: 14, fontWeight: 600, color: 'var(--white)', minWidth: 180, textAlign: 'center' }}>
          {cashflowMonths[selectedMonthIndex]}
        </span>
        <button
          onClick={() => setSelectedMonthIndex(Math.min(cashflowMonths.length - 1, selectedMonthIndex + 1))}
          disabled={selectedMonthIndex === cashflowMonths.length - 1}
          style={{ background: 'none', border: 'none', color: selectedMonthIndex === cashflowMonths.length - 1 ? 'var(--border)' : 'var(--muted)', cursor: 'pointer', padding: '2px 6px' }}
        ><ChevronRight size={18} /></button>
      </div>

      {/* Summary Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3,1fr)', gap: 12 }}>
        {[
          { label: 'Total Income',  value: cur.income,  color: 'var(--credit)' },
          { label: 'Total Expense', value: cur.expense, color: 'var(--debit)' },
          { label: 'Net Savings',   value: savings,     color: savings >= 0 ? 'var(--credit)' : 'var(--debit)' },
        ].map(({ label, value, color }) => (
          <div key={label} style={card}>
            <div style={lbl}>{label}</div>
            <div style={{ ...mono, fontSize: 24, fontWeight: 500, color }}>{inr(value)}</div>
          </div>
        ))}
      </div>

      {/* Bar Chart */}
      <div style={card}>
        <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--white)', marginBottom: 14 }}>
          Income vs Expense — Last 6 Months
        </div>
        <ResponsiveContainer width="100%" height={200}>
          <BarChart data={cashflowData} barSize={16} barGap={3}>
            <XAxis dataKey="month" tick={{ fill: 'var(--muted)', fontSize: 9 }} axisLine={false} tickLine={false} />
            <YAxis tick={{ fill: 'var(--muted)', fontSize: 9 }} axisLine={false} tickLine={false}
              tickFormatter={v => `₹${(v/1000).toFixed(0)}K`} />
            <Tooltip {...tooltipStyle} formatter={(v: number, k: string) => [inr(v), k === 'income' ? 'Income' : 'Expense']} />
            <Bar dataKey="income"  fill="#00b894" radius={[4,4,0,0]} />
            <Bar dataKey="expense" fill="#ff7675" radius={[4,4,0,0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Recurring Items */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 14 }}>
        {(['income','expense'] as const).map(type => (
          <div key={type} style={card}>
            <div style={{ fontSize: 12, fontWeight: 600, marginBottom: 14, color: type === 'income' ? 'var(--credit)' : 'var(--debit)' }}>
              {type === 'income' ? 'Regular Income' : 'Regular Expenses'}
            </div>
            {recurringItems.filter(r => r.type === type).map(item => (
              <div key={item.id} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '8px 0', borderBottom: '1px solid var(--border)' }}>
                <div>
                  <div style={{ fontSize: 12, color: 'var(--white)' }}>{item.name}</div>
                  <div style={{ fontSize: 9, color: 'var(--muted)', marginTop: 2 }}>{item.category} · {item.frequency}</div>
                </div>
                <span style={{ ...mono, fontSize: 12, color: type === 'income' ? 'var(--credit)' : 'var(--debit)', fontWeight: 500 }}>
                  {type === 'income' ? '+' : '−'}{inr(item.amount)}
                </span>
              </div>
            ))}
          </div>
        ))}
      </div>

      {/* Transaction Log */}
      <div style={card}>
        <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--white)', marginBottom: 14 }}>Transaction Log</div>
        <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: 11 }}>
          <thead>
            <tr>
              {['Date','Description','Category','Amount'].map(h => (
                <th key={h} style={{ textAlign: h === 'Amount' ? 'right' : 'left', padding: '6px 0', color: 'var(--muted)', fontWeight: 500, fontSize: 10, borderBottom: '1px solid var(--border)' }}>{h}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {allTxns.map(t => (
              <tr key={t.id} style={{ borderBottom: '1px solid var(--border)' }}>
                <td style={{ padding: '9px 0', color: 'var(--muted)' }}>{t.date}</td>
                <td style={{ padding: '9px 0', color: 'var(--white)' }}>{t.description}</td>
                <td style={{ padding: '9px 0', color: 'var(--muted)' }}>{t.category}</td>
                <td style={{ padding: '9px 0', textAlign: 'right', ...mono, color: t.type === 'Credit' ? 'var(--credit)' : 'var(--debit)', fontWeight: 500 }}>
                  {t.type === 'Credit' ? '+' : '−'}{inr(t.amount)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
