import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";
import {
  ArrowLeft,
  Upload,
  Image,
  Mic,
  BrainCircuit,
  AlertTriangle,
  CheckCircle,
  ShieldAlert,
} from "lucide-react";

import { getExpense, uploadEvidence } from "../api/expenses";
import { analyzeExpense } from "../api/analysis";
import { proposeIncident } from "../api/hitl";

import type { Expense, Analysis } from "../types/expense";
import StatusBadge from "../components/expenses/StatusBadge";

function ExpenseDetail() {
  const { id } = useParams<{ id: string }>();
  const expenseId = Number(id);

  const [expense, setExpense] = useState<Expense | null>(null);
  const [receipt, setReceipt] = useState<File | null>(null);
  const [audio, setAudio] = useState<File | null>(null);

  const [analysis, setAnalysis] = useState<Analysis | null>(null);
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [analyzing, setAnalyzing] = useState(false);
  const [proposing, setProposing] = useState(false);

  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    const loadExpense = async () => {
      try {
        const data = await getExpense(expenseId);
        setExpense(data);
      } catch {
        setError("No se pudo cargar la solicitud.");
      } finally {
        setLoading(false);
      }
    };

    if (Number.isInteger(expenseId) && expenseId > 0) {
      loadExpense();
    } else {
      setError("El identificador de la solicitud no es válido.");
      setLoading(false);
    }
  }, [expenseId]);

  const handleUpload = async () => {
    if (!receipt && !audio) {
      setError("Selecciona al menos un recibo o un audio.");
      return;
    }

    setUploading(true);
    setError("");
    setMessage("");

    try {
      await uploadEvidence(expenseId, receipt || undefined, audio || undefined);

      setMessage("Las evidencias se cargaron correctamente.");
      setReceipt(null);
      setAudio(null);

      const updatedExpense = await getExpense(expenseId);
      setExpense(updatedExpense);
    } catch (err: any) {
      setError(
        err.response?.data?.detail || "No se pudieron cargar las evidencias."
      );
    } finally {
      setUploading(false);
    }
  };

  
const handleAnalysis = async () => {
    // Comprobar si existe al menos una evidencia,
    // ya sea seleccionada o previamente guardada.
    if (
        !receipt &&
        !audio &&
        !expense?.receipt_path &&
        !expense?.audio_path
    ) {
        setError("Debes seleccionar al menos una evidencia.");
        return;
    }

    try {
        setAnalyzing(true);
        setError("");
        setMessage("");

        // Si hay archivos seleccionados, primero los guardamos.
        if (receipt || audio) {
        await uploadEvidence(
            expenseId,
            receipt || undefined,
            audio || undefined
        );

        // Actualizamos la información de la solicitud.
        const updatedExpense = await getExpense(expenseId);
        setExpense(updatedExpense);

        // Limpiamos los archivos seleccionados.
        setReceipt(null);
        setAudio(null);
        }

        // Ejecutamos el análisis con Gemini.
        const result = await analyzeExpense(expenseId);
        setAnalysis(result);

        setMessage("Análisis completado correctamente.");
    } catch (err: any) {
        setError(
        err.response?.data?.detail ||
        "No se pudo completar el análisis con Gemini."
        );
    } finally {
        setAnalyzing(false);
    }
    };


  const handleProposeIncident = async () => {
    setProposing(true);
    setError("");
    setMessage("");

    try {
      const result = await proposeIncident(expenseId);
      setMessage(
        `Incidencia propuesta correctamente. Identificador: ${result.incident_id}`
      );
    } catch (err: any) {
      setError(
        err.response?.data?.detail ||
          "No se pudo proponer la incidencia. Comprueba que exista un análisis con recomendación de investigación."
      );
    } finally {
      setProposing(false);
    }
  };

  if (loading) return <p>Cargando solicitud...</p>;
  if (!expense) return <p className="error-message">{error || "Solicitud no encontrada."}</p>;

  const recommendationLabels: Record<string, string> = {
    approve: "Recomendar aprobación",
    request_information: "Solicitar información",
    investigate: "Recomendar investigación",
    reject: "Recomendar rechazo",
  };

  return (
    <div>
      <Link to="/" className="back-link">
        <ArrowLeft size={17} />
        Volver al dashboard
      </Link>

      <section className="detail-heading">
        <div>
          <p className="eyebrow">REVISIÓN DE REEMBOLSO</p>
          <h2>Solicitud #{expense.id}</h2>
          <p>Revisión de información declarada y evidencias.</p>
        </div>
        <StatusBadge status={expense.status} />
      </section>

      {error && <div className="feedback error-message">{error}</div>}
      {message && <div className="feedback success-message">{message}</div>}

      <section className="detail-grid">
        <div className="panel">
          <h3>Información de la solicitud</h3>

          <div className="detail-row">
            <span>Empleado</span>
            <strong>{expense.employee_name}</strong>
          </div>

          <div className="detail-row">
            <span>Categoría</span>
            <strong>{expense.category}</strong>
          </div>

          <div className="detail-row">
            <span>Importe declarado</span>
            <strong>S/ {Number(expense.declared_amount).toFixed(2)}</strong>
          </div>

          <div className="detail-row">
            <span>Descripción</span>
            <strong>{expense.description}</strong>
          </div>
        </div>

        <div className="panel">
          <h3>Evidencias multimodales</h3>
          <p className="panel-description">
            Adjunta los archivos que se utilizarán para verificar la solicitud.
          </p>

          <label className="file-label">
            <Image size={19} />
            <span>Recibo o comprobante (imagen)</span>
            <input
              type="file"
              accept="image/jpeg,image/png,image/webp"
              onChange={(event) =>
                setReceipt(event.target.files?.[0] || null)
              }
            />
            <small>{receipt?.name || "Seleccionar imagen"}</small>
          </label>

          <label className="file-label">
            <Mic size={19} />
            <span>Explicación del empleado (audio)</span>
            <input
              type="file"
              accept="audio/*,.mp3,.wav,.ogg,.webm,.m4a"
              onChange={(event) =>
                setAudio(event.target.files?.[0] || null)
              }
            />
            <small>{audio?.name || "Seleccionar audio"}</small>
          </label>

          <button
            className="primary-button"
            onClick={handleAnalysis}
            disabled={
                (!receipt &&
                    !audio &&
                    !expense?.receipt_path &&
                    !expense?.audio_path) ||
                analyzing ||
                uploading
                }
          >
            <Upload size={17} />
            {uploading ? "Cargando..." : "Cargar evidencias"}
          </button>

          <div className="evidence-status">
            <p>
              Recibo: {expense.receipt_path ? "Archivo registrado" : "No registrado"}
            </p>
            <p>
              Audio: {expense.audio_path ? "Archivo registrado" : "No registrado"}
            </p>
          </div>
        </div>
      </section>

      <section className="panel analysis-panel">
        <div className="analysis-title">
          <div>
            <h3>
              <BrainCircuit size={21} />
              Análisis con FinGuard AI
            </h3>
            <p className="panel-description">
              Gemini analizará las evidencias junto con los datos oficiales y las políticas de gastos.
            </p>
          </div>

          <button
            className="primary-button"
            onClick={handleAnalysis}
            disabled={
                (!expense?.receipt_path && !expense?.audio_path) || analyzing
                }
          >
            <BrainCircuit size={17} />
            {analyzing ? "Analizando..." : "Analizar solicitud"}
          </button>
        </div>

        {!expense.receipt_path && !expense.audio_path && (
          <p className="hint">
            Primero debes cargar al menos una evidencia.
          </p>
        )}

        {analysis && (
          <div className="analysis-result">
            <div className="recommendation">
              <span>Recomendación de la IA</span>
              <strong>
                {recommendationLabels[analysis.recommendation] ||
                  analysis.recommendation}
              </strong>
              <small>
                Confianza: {(analysis.confidence * 100).toFixed(1)}%
              </small>
            </div>

            <h4>Explicación</h4>
            <p>{analysis.explanation}</p>

            <h4>Datos extraídos del recibo</h4>
            <div className="detail-row">
              <span>Comercio</span>
              <strong>{analysis.receipt?.merchant || "No identificado"}</strong>
            </div>
            <div className="detail-row">
              <span>Fecha</span>
              <strong>{analysis.receipt?.date || "No identificada"}</strong>
            </div>
            <div className="detail-row">
              <span>Importe del recibo</span>
              <strong>
                {analysis.receipt?.amount ?? "No identificado"}
                {analysis.receipt?.currency
                  ? ` ${analysis.receipt.currency}`
                  : ""}
              </strong>
            </div>

            <h4>Transcripción del audio</h4>
            <p>
              {analysis.audio_transcription || "No se proporcionó audio o no se obtuvo transcripción."}
            </p>

            <h4>Inconsistencias detectadas</h4>
            {analysis.inconsistencies.length > 0 ? (
              <ul>
                {analysis.inconsistencies.map((item, index) => (
                  <li key={index}>
                    <AlertTriangle size={15} />
                    {item}
                  </li>
                ))}
              </ul>
            ) : (
              <p>No se identificaron inconsistencias.</p>
            )}

            <h4>Información faltante</h4>
            {analysis.missing_information.length > 0 ? (
              <ul>
                {analysis.missing_information.map((item, index) => (
                  <li key={index}>{item}</li>
                ))}
              </ul>
            ) : (
              <p>No se identificó información faltante.</p>
            )}

            {analysis.recommendation === "investigate" && (
              <button
                className="warning-button"
                onClick={handleProposeIncident}
                disabled={proposing}
              >
                <ShieldAlert size={17} />
                {proposing
                  ? "Proponiendo..."
                  : "Enviar incidencia para aprobación humana"}
              </button>
            )}

            {analysis.recommendation === "approve" && (
              <p className="hint">
                <CheckCircle size={16} />
                La IA recomienda aprobar, pero la decisión final corresponde al responsable humano.
              </p>
            )}
          </div>
        )}
      </section>
    </div>
  );
}

export default ExpenseDetail;