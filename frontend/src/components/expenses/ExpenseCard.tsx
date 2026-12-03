import { Link } from "react-router-dom";
import { ArrowUpRight, UserRound } from "lucide-react";

import type { Expense } from "../../types/expense";
import StatusBadge from "./StatusBadge";

interface Props {
  expense: Expense;
}

function ExpenseCard({ expense }: Props) {
  return (
    <Link
      to={`/expenses/${expense.id}`}
      className="expense-card"
    >
      <div className="expense-card-top">
        <div className="employee-icon">
          <UserRound size={20} />
        </div>

        <StatusBadge status={expense.status} />

        <ArrowUpRight size={18} className="card-arrow" />
      </div>

      <div className="expense-card-info">
        <h3>{expense.employee_name}</h3>
        <p>{expense.description}</p>
      </div>

      <div className="expense-card-bottom">
        <div>
          <span className="muted-label">Categoría</span>
          <strong>{expense.category}</strong>
        </div>

        <div className="amount">
          <span className="muted-label">Importe declarado</span>
          <strong>
            S/ {Number(expense.declared_amount).toFixed(2)}
          </strong>
        </div>
      </div>
    </Link>
  );
}

export default ExpenseCard;