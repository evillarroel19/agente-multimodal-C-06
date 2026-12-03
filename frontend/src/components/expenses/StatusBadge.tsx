interface Props {
  status: string;
}

function StatusBadge({ status }: Props) {
  const labels: Record<string, string> = {
    pending: "Pendiente",
    approved: "Aprobado",
    rejected: "Rechazado",
    under_review: "En revisión",
    pending_approval: "Requiere aprobación",
  };

  const label = labels[status] || status;

  return (
    <span className={`status-badge status-${status}`}>
      {label}
    </span>
  );
}

export default StatusBadge;