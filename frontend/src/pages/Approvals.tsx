import { useEffect, useState } from "react";
import {
  ShieldAlert,
  CheckCircle,
  XCircle,
  Clock,
} from "lucide-react";

import {
  getPendingIncidents,
  decideIncident,
} from "../api/hitl";

import type { Incident } from "../api/hitl";

function Approvals() {
  const [incidents, setIncidents] = useState<Incident[]>([]);
  const [loading, setLoading] = useState(true);
  const [processingId, setProcessingId] = useState<number | null>(null);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const loadIncidents = async () => {
    try {
      setError("");
      const data = await getPendingIncidents();
      setIncidents(data);
    } catch {
      setError("No se pudieron cargar las incidencias.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadIncidents();
  }, []);

  const handleDecision = async (
    incidentId: number,
    decision: "approved" | "rejected"
  ) => {
    const confirmed = window.confirm(
      decision === "approved"
        ? "¿Confirmas que deseas aprobar esta incidencia?"
        : "¿Confirmas que deseas rechazar esta incidencia?"
    );

    if (!confirmed) return;

    setProcessingId(incidentId);
    setError("");
    setMessage("");

    try {
      await decideIncident(incidentId, decision);

      setMessage(
        decision === "approved"
          ? "La incidencia fue aprobada."
          : "La incidencia fue rechazada."
      );

      await loadIncidents();
    } catch (err: any) {
      setError(
        err.response?.data?.detail ||
          "No se pudo registrar la decisión."
      );
    } finally {
      setProcessingId(null);
    }
  };

  return (
    <div>
      <section className="detail-heading">
        <div>
          <p className="eyebrow">HUMAN IN THE LOOP</p>
          <h2>Revisión de incidencias</h2>
          <p>
            Las decisiones críticas requieren validación humana.
          </p>
        </div>

        <div className="approval-counter">
          <ShieldAlert size={22} />
          <strong>{incidents.length}</strong>
          <span>Pendientes</span>
        </div>
      </section>

      {message && <div className="feedback success-message">{message}</div>}
      {error && <div className="feedback error-message">{error}</div>}

      {loading && <p>Cargando incidencias...</p>}

      {!loading && incidents.length === 0 && !error && (
        <div className="empty-state">
          <CheckCircle size={35} />
          <h3>No hay incidencias pendientes</h3>
          <p>Las incidencias que requieran revisión aparecerán aquí.</p>
        </div>
      )}

      <div className="incident-list">
        {incidents.map((incident) => (
          <article className="incident-card" key={incident.id}>
            <div className="incident-header">
              <div className="incident-icon">
                <ShieldAlert size={22} />
              </div>

              <div>
                <h3>Incidencia #{incident.id}</h3>
                <span>Solicitud de gasto #{incident.expense_id}</span>
              </div>

              <span className="status-badge status-pending_approval">
                <Clock size={13} />
                Pendiente
              </span>
            </div>

            <div className="incident-content">
              <p className="muted-label">Motivo registrado</p>

              <pre className="incident-reason">
                {(() => {
                  try {
                    return JSON.stringify(
                      JSON.parse(incident.reason),
                      null,
                      2
                    );
                  } catch {
                    return incident.reason;
                  }
                })()}
              </pre>

              <p>
                <strong>Severidad:</strong> {incident.severity}
              </p>
              <p>
                <strong>Fecha:</strong>{" "}
                {incident.created_at
                  ? new Date(incident.created_at).toLocaleString()
                  : "No disponible"}
              </p>
            </div>

            <div className="incident-actions">
              <button
                className="approve-button"
                disabled={processingId === incident.id}
                onClick={() =>
                  handleDecision(incident.id, "approved")
                }
              >
                <CheckCircle size={17} />
                Aprobar
              </button>

              <button
                className="reject-button"
                disabled={processingId === incident.id}
                onClick={() =>
                  handleDecision(incident.id, "rejected")
                }
              >
                <XCircle size={17} />
                Rechazar
              </button>
            </div>
          </article>
        ))}
      </div>
    </div>
  );
}

export default Approvals;