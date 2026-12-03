import { useEffect, useState } from "react";
import { FileText, Clock, CheckCircle, AlertTriangle } from "lucide-react";

import { getExpenses } from "../api/expenses";
import type { Expense } from "../types/expense";
import ExpenseCard from "../components/expenses/ExpenseCard";

function Dashboard() {
  const [expenses, setExpenses] = useState<Expense[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const loadExpenses = async () => {
      try {
        const data = await getExpenses();
        setExpenses(data);
      } catch (err) {
        console.error(err);
        setError("No se pudieron cargar las solicitudes.");
      } finally {
        setLoading(false);
      }
    };

    loadExpenses();
  }, []);

  const pending = expenses.filter(
    (expense) => expense.status === "pending"
  ).length;

  const approved = expenses.filter(
    (expense) => expense.status === "approved"
  ).length;

  const underReview = expenses.filter(
    (expense) => expense.status === "under_review"
  ).length;

  const total = expenses.reduce(
    (sum, expense) => sum + Number(expense.declared_amount),
    0
  );

  return (
    <div>
      <section className="welcome-section">
        <div>
          <p className="eyebrow">FINANCIAL INTELLIGENCE</p>
          <h2>Control inteligente de gastos</h2>
          <p>
            Supervisa solicitudes y detecta inconsistencias
            mediante análisis multimodal con IA.
          </p>
        </div>
      </section>

      <section className="stats-grid">
        <div className="stat-card">
          <div className="stat-icon blue">
            <FileText />
          </div>
          <span>Total de solicitudes</span>
          <strong>{expenses.length}</strong>
        </div>

        <div className="stat-card">
          <div className="stat-icon orange">
            <Clock />
          </div>
          <span>Pendientes</span>
          <strong>{pending}</strong>
        </div>

        <div className="stat-card">
          <div className="stat-icon green">
            <CheckCircle />
          </div>
          <span>Aprobadas</span>
          <strong>{approved}</strong>
        </div>

        <div className="stat-card">
          <div className="stat-icon purple">
            <AlertTriangle />
          </div>
          <span>En revisión</span>
          <strong>{underReview}</strong>
        </div>
      </section>

      <section className="section-heading">
        <div>
          <h2>Solicitudes de reembolso</h2>
          <p>Selecciona una solicitud para revisar sus evidencias.</p>
        </div>

        <div className="total-amount">
          <span>Monto declarado total</span>
          <strong>S/ {total.toFixed(2)}</strong>
        </div>
      </section>

      {loading && <p>Cargando solicitudes...</p>}

      {error && <p className="error-message">{error}</p>}

      {!loading && !error && expenses.length === 0 && (
        <p>No hay solicitudes registradas.</p>
      )}

      {!loading && !error && (
        <div className="expenses-grid">
          {expenses.map((expense) => (
            <ExpenseCard
              key={expense.id}
              expense={expense}
            />
          ))}
        </div>
      )}
    </div>
  );
}

export default Dashboard;