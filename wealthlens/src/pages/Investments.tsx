import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer } from 'recharts';
import { useWealthStore } from '../store/useWealthStore';
import { inr, card, lbl, mono, tooltipStyle } from '../components/shared';

const typeColors: Record<string, string> = { Stock: '#fdcb6e', MF: '#00b894', ETF: '#6c5ce7' };

export default function Investments() {
  const { holdings } = useWealthStore();

  const totalInv = holdings.reduce((s, h) => s + h.avgBuyPrice * h.quantity, 0);
  const totalCur = holdings.reduce((s, h) => s + h.currentPrice * h.quantity, 0);
  const pl = totalCur - totalInv;
  const plPct = ((pl / totalInv) * 100).toFixed(1);

  const pieData = ['Stock','MF','ETF'].map(type => ({
    name: type,
    value: holdings.filter(h => h.type === type).reduce((s,h) => s + h.currentPrice * h.quantity, 0),
  })).filter(d => d.value > 0);

  const summary = [
    { label: 'Total Invested',  value: inr(totalInv),                                    color: 'var(--white)' },
    { label: 'Current Value',   value: inr(totalCur),                                    color: 'var(--white)' },
    { label: 'Total P&L',       value: (pl >= 0 ? '+' : '') + inr(pl),                  color: pl >= 0 ? 'var(--credit)' : 'var(--debit)' },
    { label: 'P&L %',           value: (pl >= 0 ? '+' : '') + plPct + '%',               color: pl >= 0 ? 'var(--credit)' : 'var(--debit)' },
  ];

  return (
    <div style={{ padding: 20, display: 'flex', flexDirection: 'column', gap: 16 }}>
      <h1 style={{ fontSize: 16, fontWeight: 700, color: 'var(--white)', margin: 0 }}>Investments</h1>

      {/* Summary */}
      <div style={{ ...card, display: 'grid', gridTemplateColumns: 'repeat(4,1fr)', gap: 16 }}>
        {summary.map(({ label, value, color }) => (
          <div key={label}>
            <div style={lbl}>{label}</div>
            <div style={{ ...mono, fontSize: 17, fontWeight: 500, color }}>{value}</div>
          </div>
        ))}
      </div>

      {/* Holdings + Donut */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 260px', gap: 14 }}>
        <div style={card}>
          <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--white)', marginBottom: 14 }}>Holdings</div>
          <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: 10 }}>
            <thead>
              <tr>
                {['Ticker','Name','Type','Qty','Avg Buy','Current','P&L','P&L %'].map(h => (
                  <th key={h} style={{
                    textAlign: ['Qty','Avg Buy','Current','P&L','P&L %'].includes(h) ? 'right' : 'left',
                    padding: '6px 4px', color: 'var(--muted)', fontWeight: 500,
                    borderBottom: '1px solid var(--border)',
                  }}>{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {holdings.map(h => {
                const inv = h.avgBuyPrice * h.quantity;
                const cur = h.currentPrice * h.quantity;
                const hpl = cur - inv;
                const hplp = ((hpl / inv) * 100).toFixed(1);
                const c = hpl >= 0 ? 'var(--credit)' : 'var(--debit)';
                return (
                  <tr key={h.id} style={{ borderBottom: '1px solid var(--border)' }}>
                    <td style={{ padding: '9px 4px', ...mono, fontSize: 9, color: 'var(--acc)', fontWeight: 500 }}>{h.ticker}</td>
                    <td style={{ padding: '9px 4px', color: 'var(--white)', maxWidth: 100, overflow: 'hidden', whiteSpace: 'nowrap', textOverflow: 'ellipsis' }}>{h.name}</td>
                    <td style={{ padding: '9px 4px' }}>
                      <span style={{ fontSize: 9, padding: '2px 6px', borderRadius: 3, background: `${typeColors[h.type]}22`, color: typeColors[h.type] }}>
                        {h.type}
                      </span>
                    </td>
                    <td style={{ padding: '9px 4px', textAlign: 'right', color: 'var(--muted)', ...mono }}>{h.quantity}</td>
                    <td style={{ padding: '9px 4px', textAlign: 'right', color: 'var(--muted)', ...mono }}>₹{h.avgBuyPrice.toLocaleString('en-IN')}</td>
                    <td style={{ padding: '9px 4px', textAlign: 'right', color: 'var(--white)', ...mono }}>₹{h.currentPrice.toLocaleString('en-IN')}</td>
                    <td style={{ padding: '9px 4px', textAlign: 'right', ...mono, color: c, fontWeight: 500 }}>
                      {hpl >= 0 ? '+' : ''}{inr(hpl)}
                    </td>
                    <td style={{ padding: '9px 4px', textAlign: 'right', ...mono, color: c }}>
                      {hpl >= 0 ? '+' : ''}{hplp}%
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>

        <div style={card}>
          <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--white)', marginBottom: 10 }}>Asset Allocation</div>
          <ResponsiveContainer width="100%" height={180}>
            <PieChart>
              <Pie data={pieData} cx="50%" cy="50%" innerRadius={50} outerRadius={80} paddingAngle={3} dataKey="value">
                {pieData.map((_, i) => (
                  <Cell key={i} fill={['#fdcb6e','#00b894','#6c5ce7'][i % 3]} />
                ))}
              </Pie>
              <Tooltip {...tooltipStyle} formatter={(v: number) => [inr(v)]} />
            </PieChart>
          </ResponsiveContainer>
          {pieData.map((d, i) => (
            <div key={d.name} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                <span style={{ width: 9, height: 9, borderRadius: 2, background: ['#fdcb6e','#00b894','#6c5ce7'][i % 3], display: 'inline-block' }} />
                <span style={{ fontSize: 11, color: 'var(--muted)' }}>{d.name}</span>
              </div>
              <span style={{ ...mono, fontSize: 11, color: 'var(--white)' }}>{inr(d.value)}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
