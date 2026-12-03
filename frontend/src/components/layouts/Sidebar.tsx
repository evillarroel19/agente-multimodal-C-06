import { NavLink } from "react-router-dom";
import {
  LayoutDashboard,
  FileSearch,
  ShieldCheck,
  Wallet,
} from "lucide-react";

function Sidebar() {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">
          <Wallet size={23} />
        </div>

        <div>
          <h2>FinGuard AI</h2>
          <span>Expense Intelligence</span>
        </div>
      </div>

      <p className="menu-label">GENERAL</p>

      <nav>
        <NavLink to="/" end className="nav-link">
          <LayoutDashboard size={19} />
          Dashboard
        </NavLink>

        <NavLink to="/approvals" className="nav-link">
          <ShieldCheck size={19} />
          Aprobaciones
        </NavLink>
      </nav>

      <div className="sidebar-footer">
        <FileSearch size={17} />
        <span>AI Review System</span>
      </div>
    </aside>
  );
}

export default Sidebar;