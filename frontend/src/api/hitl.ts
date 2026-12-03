import api from "./client";

export interface Incident {
  id: number;
  expense_id: number;
  reason: string;
  severity: string;
  status: string;
  created_at: string | null;
}

export const getPendingIncidents = async (): Promise<Incident[]> => {
  const response = await api.get("/hitl/incidents/pending");
  return response.data;
};

export const proposeIncident = async (expenseId: number) => {
  const response = await api.post(
    `/hitl/expenses/${expenseId}/propose`
  );
  return response.data;
};

export const decideIncident = async (
  incidentId: number,
  decision: "approved" | "rejected"
) => {
  const response = await api.post(
    `/hitl/incidents/${incidentId}/decision`,
    { decision }
  );
  return response.data;
};