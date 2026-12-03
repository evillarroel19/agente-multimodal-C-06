import api from "./client";
import type { Analysis } from "../types/expense";

export const analyzeExpense = async (
  id: number
): Promise<Analysis> => {
  const response = await api.post(
    `/analysis/expenses/${id}`
  );

  return response.data;
};