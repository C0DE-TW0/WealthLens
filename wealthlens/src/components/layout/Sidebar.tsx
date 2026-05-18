import { NavLink } from 'react-router-dom';
import {
  LayoutDashboard, Landmark, TrendingUp,
  ArrowLeftRight, CreditCard, Target, ChevronLeft, ChevronRight
} from 'lucide-react';
import { useWealthStore } from '../../store/useWealthStore';

interface SidebarProps {
  collapsed: boolean;
  onToggle: () => void;
}

const navItems = [
  { to: '/dashboard',   label: 'Dashboard',   icon: LayoutDashboard },
  { to: '/bank',        label: 'Bank',         icon: Landmark        },
  { to: '/investments', label: 'Investments',  icon: TrendingUp      },
  { to: '/cashflow',    label: 'Cashflow',     icon: ArrowLeftRight  },
  { to: '/debts',       label: 'Debts',        icon: CreditCard      },
  { to: '/goals',       label: 'Goals',        icon: Target          },
];

export default function Sidebar({ collapsed, onToggle }: SidebarProps) {
  const { user } = useWealthStore();
  const w = collapsed ? 60 : 240;

  return (
    <aside style={{
      width: w, minWidth: w, height: '100vh', position: 'sticky', top: 0,
      background: 'var(--card)', borderRight: '1px solid var(--border)',
      display: 'flex', flexDirection: 'column', transition: 'width 0.25s ease',
      overflow: 'hidden', flexShrink: 0,
    }}>
      {/* Logo */}
      <div style={{
        padding: collapsed ? '16px 0' : '16px 16px',
        display: 'flex', alignItems: 'center', gap: 10,
        borderBottom: '1px solid var(--border)',
        justifyContent: collapsed ? 'center' : 'flex-start',
      }}>
        <div style={{
          width: 28, height: 28, borderRadius: 7, background: 'var(--acc)',
          display: 'flex', alignItems: 'center', justifyContent: 'center',
          fontSize: 12, fontWeight: 700, color: '#fff', flexShrink: 0,
        }}>W</div>
        {!collapsed && (
          <span style={{ fontWeight: 700, fontSize: 14, color: 'var(--white)', whiteSpace: 'nowrap' }}>
            WealthLens
          </span>
        )}
      </div>

      {/* Nav */}
      <nav style={{ flex: 1, padding: '10px 6px' }}>
        {!collapsed && (
          <div style={{
            fontSize: 9, color: 'var(--muted)', letterSpacing: '0.1em',
            textTransform: 'uppercase', padding: '4px 8px 8px',
          }}>MENU</div>
        )}
        {navItems.map(({ to, label, icon: Icon }) => (
          <NavLink
            key={to}
            to={to}
            style={({ isActive }) => ({
              display: 'flex', alignItems: 'center', gap: 10,
              padding: collapsed ? '10px' : '9px 10px',
              borderRadius: 7, marginBottom: 2, textDecoration: 'none',
              background: isActive ? 'var(--acc)' : 'transparent',
              color: isActive ? '#fff' : 'var(--muted)',
              fontSize: 13, fontWeight: isActive ? 600 : 400,
              justifyContent: collapsed ? 'center' : 'flex-start',
              transition: 'all 0.15s',
            })}
          >
            <Icon size={16} style={{ flexShrink: 0 }} />
            {!collapsed && label}
          </NavLink>
        ))}
      </nav>

      {/* Footer */}
      <div style={{ borderTop: '1px solid var(--border)', padding: '8px 6px' }}>
        <button
          onClick={onToggle}
          style={{
            width: '100%', padding: '5px', borderRadius: 6, background: 'transparent',
            border: 'none', cursor: 'pointer', display: 'flex',
            alignItems: 'center', justifyContent: collapsed ? 'center' : 'flex-end',
            color: 'var(--muted)', marginBottom: 6,
          }}
        >
          {collapsed ? <ChevronRight size={14} /> : <ChevronLeft size={14} />}
        </button>
        {!collapsed && user && (
          <div style={{ display: 'flex', alignItems: 'center', gap: 10, padding: '4px 8px' }}>
            <div style={{
              width: 30, height: 30, borderRadius: '50%', background: 'var(--acc)',
              display: 'flex', alignItems: 'center', justifyContent: 'center',
              fontSize: 10, fontWeight: 700, color: '#fff', flexShrink: 0,
            }}>{user.initials}</div>
            <div>
              <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--white)', whiteSpace: 'nowrap' }}>
                {user.name}
              </div>
              <div style={{ fontSize: 10, color: 'var(--muted)', whiteSpace: 'nowrap' }}>
                {user.email}
              </div>
            </div>
          </div>
        )}
      </div>
    </aside>
  );
}
