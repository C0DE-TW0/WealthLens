import {
  BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer,
} from 'recharts';
import { useWealthStore } from '../store/useWealthStore';
import { inr, card, lbl, mono, chip, pill, CategoryDot, tooltipStyle } from '../components/shared';

export default function Dashboard() {
  const store = useWealthStore();
  const recent = store.getRecentTransactions(5);
  const bankBal = store.totalBankBalance();
  const inv = store.totalCurrentValue();
  const debt = store.totalDebt();
  const goals = store.totalGoalsSaved();

  const stats = [
    { label: 'Bank Balance',    value: bankBal,  change: '+₹12,000', pct: '+1.4%', pos: true  },
    { label: 'Investments',     value: inv,      change: '+₹90,000', pct: '+8.5%', pos: true  },
    { label: 'Outstanding Debt',value: debt,     change: '−₹18,000', pct: '−3.8%', pos: false },
    { label: 'Savings Goals',   value: goals,    change: '+₹16,000', pct: '+4.5%', pos: true  },
  ];

  return (
    <div style={{ padding: 20, display: 'flex', flexDirection: 'column', gap: 16 }}>
      {/* Net Worth Hero */}
      <div style={{
        background: 'linear-gradient(135deg,#4c42b8 0%,#6c5ce7 55%,#a29bfe 100%)',
        borderRadius: 12, padding: '26px 28px',
      }}>
        <div style={{ fontSize: 10, color: 'rgba(255,255,255,0.65)', textTransform: 'uppercase', letterSpacing: '0.1em', marginBottom: 8 }}>
          Total Net Worth
        </div>
        <div style={{ ...mono, fontSize: 38, fontWeight: 500, color: '#fff', letterSpacing: '-0.02em' }}>
          {inr(store.netWorth)}
        </div>
        <div style={{ fontSize: 12, color: 'rgba(255,255,255,0.85)', marginTop: 10 }}>
          ▲ +{inr(store.netWorthChange)} (+{store.netWorthChangePct}%) this month
        </div>
      </div>

      {/* Stat Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4,1fr)', gap: 10 }}>
        {stats.map(({ label, value, change, pct, pos }) => (
          <div key={label} style={card}>
            <div style={lbl}>{label}</div>
            <div style={{ ...mono, fontSize: 18, fontWeight: 500, color: 'var(--white)', marginBottom: 8 }}>
              {inr(value)}
            </div>
            <span style={chip(pos)}>{change} {pct}</span>
          </div>
        ))}
      </div>

      {/* Charts row */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 14 }}>
        <div style={card}>
          <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--white)', marginBottom: 2 }}>Net Worth Trend</div>
          <div style={{ fontSize: 10, color: 'var(--muted)', marginBottom: 12 }}>₹ Last 6 months</div>
          <ResponsiveContainer width="100%" height={150}>
            <BarChart data={store.netWorthTrend} barSize={24}>
              <XAxis dataKey="month" tick={{ fill: 'var(--muted)', fontSize: 9 }} axisLine={false} tickLine={false} />
              <YAxis hide />
              <Tooltip {...tooltipStyle} formatter={(v: number) => [inr(v), 'Net Worth']} />
              <Bar dataKey="value" fill="#6c5ce7" radius={[4,4,0,0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
        <div style={card}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
            <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--white)' }}>Monthly Cashflow</div>
            <div style={{ display: 'flex', gap: 12 }}>
              {[['#00b894','Income'],['#ff7675','Expense']].map(([c,l]) => (
                <span key={l} style={{ fontSize: 9, color: 'var(--muted)', display:'flex',alignItems:'center',gap:4 }}>
                  <span style={{ width:8,height:8,borderRadius:2,background:c,display:'inline-block' }} />{l}
                </span>
              ))}
            </div>
          </div>
          <ResponsiveContainer width="100%" height={150}>
            <BarChart data={store.cashflowData} barSize={10} barGap={2}>
              <XAxis dataKey="month" tick={{ fill: 'var(--muted)', fontSize: 9 }} axisLine={false} tickLine={false} />
              <YAxis hide />
              <Tooltip {...tooltipStyle} formatter={(v: number, k: string) => [inr(v), k === 'income' ? 'Income' : 'Expense']} />
              <Bar dataKey="income"  fill="#00b894" radius={[3,3,0,0]} />
              <Bar dataKey="expense" fill="#ff7675" radius={[3,3,0,0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Recent Transactions */}
      <div style={card}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 14 }}>
          <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--white)' }}>Recent Transactions</div>
          <span style={{ fontSize: 10, color: 'var(--acc)', cursor: 'pointer' }}>View all →</span>
        </div>
        {recent.map((t) => (
          <div key={t.id} style={{
            display: 'flex', alignItems: 'center', gap: 12,
            padding: '9px 0', borderBottom: '1px solid var(--border)',
          }}>
            <CategoryDot cat={t.category} />
            <div style={{ flex: 1 }}>
              <div style={{ fontSize: 12, color: 'var(--white)' }}>{t.description}</div>
              <div style={{ fontSize: 9, color: 'var(--muted)', marginTop: 1 }}>{t.category}</div>
            </div>
            <div style={{ fontSize: 10, color: 'var(--muted)' }}>{t.date}</div>
            <span style={pill(t.type === 'Credit')}>{t.type}</span>
            <div style={{
              ...mono, fontSize: 12,
              color: t.type === 'Credit' ? 'var(--credit)' : 'var(--debit)',
              fontWeight: 500, minWidth: 80, textAlign: 'right',
            }}>
              {t.type === 'Credit' ? '+' : '−'}{inr(t.amount)}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
