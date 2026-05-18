import { useWealthStore } from '../store/useWealthStore';
import { inr, card, lbl, mono } from '../components/shared';
import { ProgressBar } from '../components/shared';

export default function Debts() {
  const { debts, debtPayments, totalDebt } = useWealthStore();
  const tot = totalDebt();

  return (
    <div style={{ padding: 20, display: 'flex', flexDirection: 'column', gap: 16 }}>
      <h1 style={{ fontSize: 16, fontWeight: 700, color: 'var(--white)', margin: 0 }}>Debt Tracker</h1>

      {/* Summary */}
      <div style={{ ...card, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <div style={lbl}>Total Outstanding</div>
          <div style={{ ...mono, fontSize: 28, fontWeight: 500, color: 'var(--debit)' }}>{inr(tot)}</div>
        </div>
        <div style={{ textAlign: 'right' }}>
          <div style={{ fontSize: 11, color: 'var(--muted)' }}>{debts.length} active loans</div>
          <div style={{ fontSize: 11, color: 'var(--muted)', marginTop: 4 }}>
            Total EMI: {inr(debts.reduce((s,d) => s + d.emi, 0))}/mo
          </div>
        </div>
      </div>

      {/* Debt Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2,1fr)', gap: 14 }}>
        {debts.map(d => {
          const pct = Math.round((d.paidAmount / d.totalAmount) * 100);
          return (
            <div key={d.id} style={{ ...card, borderLeft: `3px solid ${d.color}` }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
                <div>
                  <div style={{ fontSize: 14, fontWeight: 600, color: 'var(--white)' }}>{d.name}</div>
                  <div style={{ fontSize: 11, color: 'var(--muted)', marginTop: 2 }}>{d.lender}</div>
                </div>
                <span style={{
                  fontSize: 9, fontWeight: 600, padding: '3px 8px', borderRadius: 4,
                  background: `${d.color}22`, color: d.color, height: 'fit-content',
                }}>{d.type}</span>
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3,1fr)', gap: 10, marginBottom: 16 }}>
                {[
                  { label: 'Outstanding', value: inr(d.outstanding), color: 'var(--debit)' },
                  { label: 'Monthly EMI', value: inr(d.emi),         color: 'var(--white)' },
                  { label: 'Interest',    value: d.interestRate + '%',color: 'var(--amber)' },
                ].map(({ label, value, color }) => (
                  <div key={label}>
                    <div style={{ ...lbl, marginBottom: 3 }}>{label}</div>
                    <div style={{ ...mono, fontSize: 14, fontWeight: 500, color }}>{value}</div>
                  </div>
                ))}
              </div>
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 6 }}>
                <span style={{ fontSize: 9, color: 'var(--muted)' }}>{pct}% paid off</span>
                <span style={{ fontSize: 9, color: 'var(--muted)' }}>{inr(d.paidAmount)} of {inr(d.totalAmount)}</span>
              </div>
              <ProgressBar pct={pct} color={d.color} />
            </div>
          );
        })}
      </div>

      {/* Recent Payments */}
      <div style={card}>
        <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--white)', marginBottom: 14 }}>Recent Payments</div>
        {debtPayments.map(p => {
          const debt = debts.find(d => d.id === p.debtId);
          return (
            <div key={p.id} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '10px 0', borderBottom: '1px solid var(--border)' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
                <span style={{ width: 8, height: 8, borderRadius: '50%', background: debt?.color || 'var(--acc)', display: 'inline-block', flexShrink: 0 }} />
                <div>
                  <div style={{ fontSize: 12, color: 'var(--white)' }}>{p.description}</div>
                  <div style={{ fontSize: 9, color: 'var(--muted)', marginTop: 1 }}>{debt?.type}</div>
                </div>
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
                <span style={{ fontSize: 10, color: 'var(--muted)' }}>{p.date}</span>
                <span style={{ ...mono, fontSize: 12, color: 'var(--debit)', fontWeight: 500 }}>−{inr(p.amount)}</span>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
