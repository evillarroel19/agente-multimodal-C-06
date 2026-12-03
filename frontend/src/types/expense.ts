export interface Expense {
  id: number;
  employee_name: string;
  category: string;
  declared_amount: number;
  description: string;
  status: string;
  receipt_path?: string | null;
  audio_path?: string | null;
}

export interface Analysis {
  success: boolean;
  analysis_id: number;
  expense_id: number;
  analysis_mode: string;
  receipt: {
    merchant: string | null;
    date: string | null;
    amount: number | null;
    currency: string | null;
    items: string[];
  };
  audio_transcription: string | null;
  inconsistencies: string[];
  missing_information: string[];
  recommendation: string;
  explanation: string;
  confidence: number;
}