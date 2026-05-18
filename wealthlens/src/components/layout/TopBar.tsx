import { Bell } from 'lucide-react';

export default function TopBar() {
  const now = new Date();
  const greet =
    now.getHours() < 12 ? 'Good morning' :
    now.getHours() < 17 ? 'Good afternoon' : 'Good evening';
  const date = now.toLocaleDateString('en-IN', {
    weekday: 'long', day: 'numeric', month: 'long', year: 'numeric',
  });

  return (
    <header style={{
      padding: '14px 24px', borderBottom: '1px solid var(--border)',
      display: 'flex', justifyContent: 'space-between', alignItems: 'center',
      background: 'var(--bg)', flexShrink: 0, position: 'sticky', top: 0, zIndex: 10,
    }}>
      <div>
        <div style={{ fontSize: 15, fontWeight: 600, color: 'var(--white)' }}>
          {greet}, Pratham 👋
        </div>
        <div style={{ fontSize: 11, color: 'var(--muted)', marginTop: 1 }}>{date}</div>
      </div>
      <button style={{
        width: 36, height: 36, borderRadius: '50%', background: 'var(--el)',
        display: 'flex', alignItems: 'center', justifyContent: 'center',
        border: '1px solid var(--border)', cursor: 'pointer', color: 'var(--muted)',
      }}>
        <Bell size={15} />
      </button>
    </header>
  );
}
