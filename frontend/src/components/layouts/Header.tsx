import { Bell, ShieldCheck } from "lucide-react";
import { useLocation } from "react-router-dom";

function Header() {
  const location = useLocation();

  const titles: Record<string, string> = {
    "/": "Panel de control",
    "/approvals": "Revisión de incidencias",
  };

  const title = location.pathname.startsWith("/expenses/")
    ? "Análisis de solicitud"
    : titles[location.pathname] || "FinGuard AI";

  return (
    <header className="header">
      <div>
        <h1>{title}</h1>
        <p>Sistema inteligente de revisión de gastos</p>
      </div>

      <div className="header-actions">
        <span className="system-status">
          <span className="status-dot" />
          Sistema activo
        </span>

        <button className="icon-button" title="Notificaciones">
          <Bell size={19} />
        </button>

        <div className="user-avatar">
          <ShieldCheck size={20} />
        </div>
      </div>
    </header>
  );
}

export default Header;