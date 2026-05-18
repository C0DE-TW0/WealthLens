import { useWealthStore } from '../store/useWealthStore';
import { inr, card, lbl, mono, chip, pill, CategoryDot } from '../components/shared';

export default function Bank() {
  const store = useWealthStore();
  const txns = store.getTransactionsByAccount(store.selectedAccountId);
  const selectedAcc = store.bankAccounts.find(a => a.id === store.selectedAccountId);
  const total = store.totalBankBalance();

  return (
    <div style={{ padding: 20, display: 'flex', flexDirection: 'column', gap: 16 }}>
      {/* Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <h1 style={{ fontSize: 16, fontWeight: 700, color: 'var(--white)', margin: 0 }}>Bank Accounts</h1>
          <p style={{ fontSize: 11, color: 'var(--muted)', marginTop: 3 }}>Manage your bank accounts and transactions</p>
        </div>
        <button style={{
          background: 'var(--acc)', color: '#fff', border: 'none',
          borderRadius: 8, padding: '8px 16px', fontSize: 12, fontWeight: 600, cursor: 'pointer',
        }}>+ Add New</button>
      </div>

      {/* Account Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3,1fr)', gap: 14 }}>
        {store.bankAccounts.map(acc => (
          <div
            key={acc.id}
            onClick={() => store.setSelectedAccount(acc.id)}
            style={{
              ...card, cursor: 'pointer', transition: 'border-color 0.2s',
              borderColor: store.selectedAccountId === acc.id ? acc.color : 'var(--border)',
            }}
          >
            <span style={{
              fontSize: 9, fontWeight: 700, padding: '3px 8px', borderRadius: 4,
              background: `${acc.color}22`, color: acc.color,
            }}>{acc.type}</span>
            <div style={{ fontSize: 14, fontWeight: 600, color: 'var(--white)', marginTop: 12, marginBottom: 2 }}>
              {acc.name}
            </div>
            <div style={{ fontSize: 10, color: 'var(--muted)', marginBottom: 14 }}>{acc.bank}</div>
            <div style={{ ...mono, fontSize: 24, fontWeight: 500, color: 'var(--white)', marginBottom: 6 }}>
              {inr(acc.balance)}
            </div>
            <div style={{ fontSize: 10, color: acc.color }}>+{acc.interestRate}</div>
          </div>
        ))}
      </div>

      {/* Total Balance Bar */}
      <div style={{ ...card, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <div style={lbl}>Total Bank Balance</div>
          <div style={{ ...mono, fontSize: 22, fontWeight: 500, color: 'var(--white)' }}>{inr(total)}</div>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <span style={chip(true)}>▲ +₹12,000 this month</span>
          <button style={{
            display: 'flex', alignItems: 'center', gap: 6,
            background: 'var(--el)', color: 'var(--white)',
            border: '1px solid var(--border)', borderRadius: 7,
            padding: '7px 14px', fontSize: 11, cursor: 'pointer',
          }}>⇄ Transfer</button>
        </div>
      </div>

      {/* Transactions Table */}
      <div style={card}>
        <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--white)', marginBottom: 16 }}>
          Recent Transactions — {selectedAcc?.name}
        </div>
        <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: 11 }}>
          <thead>
            <tr>
              {['Date','Description','Category','Type','Amount'].map(h => (
                <th key={h} style={{
                  textAlign: h === 'Amount' ? 'right' : 'left',
                  padding: '6px 0', color: 'var(--muted)', fontWeight: 500,
                  fontSize: 10, borderBottom: '1px solid var(--border)',
                }}>{h}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {txns.map(t => (
              <tr key={t.id} style={{ borderBottom: '1px solid var(--border)' }}>
                <td style={{ padding: '10px 0', color: 'var(--muted)' }}>{t.date}</td>
                <td style={{ padding: '10px 0', color: 'var(--white)' }}>
                  <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                    <CategoryDot cat={t.category} />
                    {t.description}
                  </div>
                </td>
                <td style={{ padding: '10px 0', color: 'var(--muted)' }}>{t.category}</td>
                <td style={{ padding: '10px 0' }}>
                  <span style={pill(t.type === 'Credit')}>{t.type}</span>
                </td>
                <td style={{
                  padding: '10px 0', textAlign: 'right',
                  ...mono, color: t.type === 'Credit' ? 'var(--credit)' : 'var(--debit)',
                  fontWeight: 500,
                }}>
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
