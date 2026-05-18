import { useWealthStore } from '../store/useWealthStore';
import { inr, card, lbl, mono, chip } from '../components/shared';
import { ProgressBar } from '../components/shared';

export default function Goals() {
  const { savingsGoals } = useWealthStore();

  const totalTarget = savingsGoals.reduce((s,g) => s + g.targetAmount, 0);
  const totalSaved  = savingsGoals.reduce((s,g) => s + g.currentAmount, 0);
  const overallPct  = Math.round((totalSaved / totalTarget) * 100);

  return (
    <div style={{ padding: 20, display: 'flex', flexDirection: 'column', gap: 16 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <h1 style={{ fontSize: 16, fontWeight: 700, color: 'var(--white)', margin: 0 }}>Savings Goals</h1>
        <button style={{
          background: 'var(--acc)', color: '#fff', border: 'none',
          borderRadius: 8, padding: '8px 16px', fontSize: 12, fontWeight: 600, cursor: 'pointer',
        }}>+ New Goal</button>
      </div>

      {/* Overview */}
      <div style={{ ...card, display: 'grid', gridTemplateColumns: 'repeat(3,1fr)', gap: 16 }}>
        <div>
          <div style={lbl}>Total Saved</div>
          <div style={{ ...mono, fontSize: 20, fontWeight: 500, color: 'var(--credit)' }}>{inr(totalSaved)}</div>
        </div>
        <div>
          <div style={lbl}>Total Target</div>
          <div style={{ ...mono, fontSize: 20, fontWeight: 500, color: 'var(--white)' }}>{inr(totalTarget)}</div>
        </div>
        <div>
          <div style={lbl}>Overall Progress</div>
          <div style={{ ...mono, fontSize: 20, fontWeight: 500, color: overallPct >= 80 ? 'var(--credit)' : 'var(--acc)' }}>
            {overallPct}%
          </div>
        </div>
      </div>

      {/* Goal Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2,1fr)', gap: 14 }}>
        {savingsGoals.map(g => {
          const pct = Math.round((g.currentAmount / g.targetAmount) * 100);
          const remaining = g.targetAmount - g.currentAmount;
          return (
            <div key={g.id} style={card}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 16 }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                  <span style={{ fontSize: 28 }}>{g.icon}</span>
                  <div>
                    <div style={{ fontSize: 14, fontWeight: 600, color: 'var(--white)' }}>{g.name}</div>
                    <div style={{ fontSize: 10, color: 'var(--muted)', marginTop: 2 }}>Target: {g.targetDate}</div>
                  </div>
                </div>
                <span style={chip(pct >= 80)}>{pct}%</span>
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12, marginBottom: 14 }}>
                <div>
                  <div style={lbl}>Saved</div>
                  <div style={{ ...mono, fontSize: 15, fontWeight: 500, color: 'var(--white)' }}>{inr(g.currentAmount)}</div>
                </div>
                <div>
                  <div style={lbl}>Target</div>
                  <div style={{ ...mono, fontSize: 15, fontWeight: 500, color: 'var(--muted)' }}>{inr(g.targetAmount)}</div>
                </div>
              </div>
              <ProgressBar pct={pct} />
              <div style={{ marginTop: 8, fontSize: 10, color: 'var(--muted)' }}>
                {inr(remaining)} remaining
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
