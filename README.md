# FinGuard AI

**Sistema multimodal de apoyo a la revisión de reembolsos empresariales.**

| Información | Valor |
|---|---|
| Caso | C-06 |
| Semilla | 6529 |
| Versión | 1.0.0 |
| Backend | Python + FastAPI |
| Frontend | React + TypeScript + Vite |
| Base de datos | SQLite |
| Modelo de IA | Gemini |

## 1. Descripción

FinGuard AI es una aplicación que ayuda al personal de finanzas a revisar solicitudes de reembolso de gastos empresariales.

Combina tres fuentes de información:

- **Imagen:** comprobante o recibo del gasto.
- **Audio:** explicación proporcionada por el empleado.
- **Datos estructurados:** solicitud registrada y política de gastos.

El agente analiza las evidencias, consulta los datos oficiales, identifica inconsistencias y genera una recomendación estructurada.

El sistema incorpora un flujo de aprobación humana: el agente no aprueba ni rechaza definitivamente los reembolsos. Las incidencias que requieren investigación pueden enviarse a revisión por un responsable.

## 2. Funcionalidades principales

- Visualización de solicitudes de gastos.
- Carga de comprobantes y archivos de audio.
- Análisis multimodal mediante Gemini.
- Consulta de solicitudes y políticas almacenadas.
- Recomendaciones estructuradas.
- Propuesta de incidencias para revisión humana.
- Aprobación o rechazo de incidencias.

## 3. Arquitectura

La solución está dividida en dos aplicaciones:

```text
FinGuard AI
│
├── frontend/
│   └── React + TypeScript + Vite
│       ├── api/
│       ├── components/
│       ├── pages/
│       └── types/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── agent/
│   │   ├── database/
│   │   ├── hitl/
│   │   ├── memory/
│   │   ├── scenario/
│   │   ├── services/
│   │   └── tools/
│   │
│   ├── data/
│   │   ├── finguard.db
│   │   └── evidence/
│   │
│   ├── requirements.txt
│   └── .env
│
├── docs/
│   ├── evidencia/
│   ├── informe.md
│   └── decisiones.md
│
├── README.md
└── .gitignore
```

### Flujo de procesamiento

```text
Solicitud de reembolso
        |
        v
Carga de comprobante y audio
        |
        v
Consulta de datos y políticas
        |
        v
Análisis multimodal con Gemini
        |
        v
Comparación de fuentes
        |
        v
Recomendación estructurada
        |
        v
Revisión del usuario
        |
        v
Propuesta de incidencia
        |
        v
Aprobación o rechazo humano
```

## 4. Requisitos previos

Antes de ejecutar el proyecto, se necesita:

- Python 3.12.
- Node.js y npm.
- Una clave API de Gemini.
- Git 

## 5. Configuración del backend

### 5.1. Crear y activar el entorno virtual

Desde la raíz del repositorio:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 5.2. Instalar dependencias

```powershell
pip install -r requirements.txt
```

### 5.3. Configurar variables de entorno

Crear el archivo `backend/.env` y copiar el contendio del archivo `backend/.env.example`:
Reemplaza `your api key` por una clave válida de Gemini.


### 5.4. Inicializar la base de datos

Desde la carpeta `backend`, con el entorno virtual activado:

```powershell
$env:PYTHONPATH = "..\backend"
python -m app.database.init_db
```

### 5.5. Cargar el escenario inicial

```powershell
python -m app.scenario.seed
```

Este comando inicializa los datos del escenario.

### 5.6. Ejecutar el backend

```powershell
uvicorn app.main:app --reload
```

El backend estará disponible en:

```text
http://127.0.0.1:8000
```

La documentación interactiva de la API estará disponible en:

```text
http://127.0.0.1:8000/docs
```

## 6. Configuración del frontend

Abrir una segunda terminal desde la raíz del repositorio.

### 6.1. Instalar dependencias

```powershell
cd frontend
npm install
```

### 6.2. Configurar la URL del backend

Crear el archivo `frontend/.env`:

```env
VITE_API_URL=http://127.0.0.1:8000
```

### 6.3. Ejecutar el frontend

```powershell
npm run dev
```

La interfaz estará disponible en:

```text
http://localhost:5173
```

Para comprobar que el frontend compila:

```powershell
npm run build
```

## 7. Ejecución completa

Para utilizar FinGuard AI:

1. Iniciar el backend desde la carpeta `backend`.
2. Iniciar el frontend desde la carpeta `frontend`.
3. Abrir `http://localhost:5173`.
4. Seleccionar una solicitud de gasto.
5. Cargar el comprobante y el audio correspondiente.
6. Ejecutar el análisis.
7. Revisar la información extraída, los hallazgos y la recomendación.
8. Si el análisis recomienda investigar, proponer una incidencia para revisión humana.
9. Abrir la sección de aprobaciones.
10. Aprobar o rechazar la incidencia.

## 8. Recomendaciones del agente

El agente contempla cuatro posibles recomendaciones:

| Recomendación | Descripción |
|---|---|
| `approve` | Recomendar aprobación |
| `request_information` | Solicitar información adicional |
| `investigate` | Recomendar investigación |
| `reject` | Recomendar rechazo |

Estas recomendaciones no constituyen una decisión definitiva (en el caso de approve)

## 9. Persistencia

La información se almacena localmente:

- Base de datos: `backend/data/finguard.db`
- Evidencias: `backend/data/evidence/`

La base de datos contiene solicitudes, políticas, análisis, incidencias y mensajes de conversación.

**Nota:** Los archivos se generarán al ejecutar los pasos del punto 5.4

## 10. Documentación adicional

La documentación técnica y las evidencias se encuentran en:

```text
docs/
├── informe.md
├── decisiones.md
└── evidencia/
```

- `informe.md`: arquitectura, diseño del agente, flujo multimodal, memoria, intervención humana, pruebas y limitaciones.
- `decisiones.md`: decisiones de diseño y criterios técnicos.
- `evidencia/`: capturas de pantalla de la ejecución y validación del proyecto.

## 11. Limitaciones conocidas

- El análisis depende de la disponibilidad del servicio Gemini.
- El proveedor puede responder temporalmente con errores `503 UNAVAILABLE`.
- No se implementó una plataforma avanzada de observabilidad.
- No se desarrolló una suite automatizada de pruebas de código.
