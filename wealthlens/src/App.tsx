import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { Layout } from './components/layout';
import Dashboard from './pages/Dashboard';
import Bank from './pages/Bank';
import Investments from './pages/Investments';
import Cashflow from './pages/Cashflow';
import Debts from './pages/Debts';
import Goals from './pages/Goals';
import Login from './pages/Login';

// Wraps any route that requires a valid JWT token.
// Redirects to /login if none is found, preserving the intended destination.
function PrivateRoute({ children }: { children: React.ReactNode }) {
  const token = localStorage.getItem('token');
  return token ? <>{children}</> : <Navigate to="/login" replace />;
}

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Public */}
        <Route path="/login" element={<Login />} />

        {/* Protected — all nested routes require a token */}
        <Route
          path="/"
          element={
            <PrivateRoute>
              <Layout />
            </PrivateRoute>
          }
        >
          <Route index element={<Navigate to="/dashboard" replace />} />
          <Route path="dashboard"   element={<Dashboard />} />
          <Route path="bank"        element={<Bank />} />
          <Route path="investments" element={<Investments />} />
          <Route path="cashflow"    element={<Cashflow />} />
          <Route path="debts"       element={<Debts />} />
          <Route path="goals"       element={<Goals />} />
          <Route path="*"           element={<Navigate to="/dashboard" replace />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}