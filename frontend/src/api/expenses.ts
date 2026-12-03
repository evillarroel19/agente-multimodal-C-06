import api from "./client";
import type { Expense } from "../types/expense";

export const getExpenses = async (): Promise<Expense[]> => {
  const response = await api.get("/expenses/");
  return response.data;
};

export const getExpense = async (
  id: number
): Promise<Expense> => {
  const response = await api.get(`/expenses/${id}`);
  return response.data;
};

export const uploadEvidence = async (
  id: number,
  receipt?: File,
  audio?: File
) => {
  const formData = new FormData();

  if (receipt) formData.append("receipt", receipt);
  if (audio) formData.append("audio", audio);

  const response = await api.post(
    `/expenses/${id}/evidence`,
    formData
  );

  return response.data;
};