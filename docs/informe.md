# FinGuard AI
## Informe técnico del trabajo integrador – Módulo 4

**Identificador del caso:** C-06  
**Semilla:** 6529  
**Versión:** 1.0.0  
**Proyecto:** FinGuard AI

---

## 1. Problema y contexto operativo

En un proceso tradicional de reembolso, el responsable de finanzas debe revisar manualmente los datos declarados, los comprobantes y las explicaciones de los empleados. Esta revisión puede ser lenta y dificultar la detección de contradicciones entre distintas fuentes de información.

FinGuard AI aborda este problema centralizando las evidencias y utilizando un agente para:

- Extraer información de comprobantes de gastos.
- Analizar explicaciones proporcionadas mediante audio.
- Consultar los datos estructurados de la solicitud.
- Contrastar la información con las políticas de gastos.
- Identificar inconsistencias y datos faltantes.
- Recomendar una acción para la revisión humana.

**Usuario operativo:** responsable o analista de finanzas encargado de revisar solicitudes de reembolso.

**Decisión apoyada:** determinar si una solicitud puede continuar su proceso, requiere información adicional o debe ser investigada.

## 2. Arquitectura de la solución

La aplicación está organizada en dos componentes principales:

- **Frontend:** React, TypeScript y Vite. Proporciona la interfaz para consultar solicitudes, cargar evidencias, visualizar análisis y revisar incidencias.
- **Backend:** Python y FastAPI. Expone los endpoints, coordina el agente, consulta la base de datos y gestiona el flujo de aprobación humana.

Se utiliza SQLite para almacenar las solicitudes, las políticas, los análisis, las incidencias y los mensajes de conversación. Gemini se utiliza como modelo de inteligencia artificial para el análisis multimodal.

## 3. Objetivo y alcance del agente

El agente tiene como objetivo analizar las evidencias asociadas a una solicitud de reembolso y producir una evaluación estructurada que facilite la revisión del responsable de finanzas.

### Flujo general

1. El usuario selecciona una solicitud.
2. Carga el comprobante y, cuando corresponde, el audio explicativo.
3. El backend almacena las evidencias.
4. El agente consulta los datos estructurados y la política aplicable.
5. El modelo analiza las evidencias y genera una respuesta estructurada.
6. El backend registra el análisis.
7. El usuario revisa la recomendación.
8. Si corresponde investigar, puede enviar una incidencia al flujo de aprobación humana.
9. Un responsable aprueba o rechaza la incidencia.

## 4. Tools y semillas

| Componente | Tecnología |
|---|---|
| Interfaz | React |
| Lenguaje del frontend | TypeScript |
| Herramienta de desarrollo frontend | Vite |
| Backend | Python |
| API | FastAPI |
| Persistencia | SQLite |
| ORM | SQLAlchemy |
| Modelo de IA | Gemini |
| Validación de datos | Pydantic |
| Comunicación frontend-backend | Axios |

## 5. Intervención humana (Human-in-the-Loop)

La intervención humana evita que una recomendación generada por el modelo se convierta automáticamente en una decisión definitiva.

El flujo contempla:

1. El agente analiza la solicitud.
2. El agente genera una recomendación.
3. Si la recomendación es `investigate`, el usuario puede proponer una incidencia.
4. La incidencia queda pendiente de revisión.
5. El responsable consulta la incidencia.
6. El responsable aprueba o rechaza.
7. El sistema registra el resultado.

La propuesta de incidencia y la decisión del responsable son acciones distintas. La primera solicita una revisión; la segunda resuelve la incidencia.

## 6. Memoria y contexto entre interacciones

FinGuard AI dispone de persistencia de mensajes asociados a una solicitud.

Los mensajes se almacenan en SQLite y pueden recuperarse posteriormente para proporcionar contexto a nuevas interacciones.

La memoria funciona mediante persistencia e inyección de contexto: los mensajes anteriores se recuperan desde la base de datos y se incorporan al contexto enviado al modelo cuando corresponde.

Esto no significa que el modelo haya sido entrenado nuevamente ni que sus parámetros hayan cambiado. La continuidad se consigue mediante información almacenada por la aplicación.

## 7. Gestión de contradicciones y fuentes de información
FinGuard AI trabaja con distintas fuentes de información que pueden presentar datos inconsistentes entre sí. Por ello, el agente no debe asumir que toda la información proporcionada es correcta ni considerar automáticamente que una contradicción representa un fraude.

Se distinguen cuatro elementos durante el procesamiento:
1. Percepción: extracción de información del comprobante mediante análisis de imágenes y del contenido del audio mediante procesamiento multimodal.
2. Datos maestros: información registrada en la solicitud de reembolso y las políticas de gastos almacenadas en SQLite.
3. Inferencia: comparación de los datos obtenidos para identificar diferencias, información faltante o posibles incumplimientos.
4. Acción: generación de una recomendación y, cuando corresponde, propuesta de una incidencia para revisión humana.
Por ejemplo, si el empleado declara un gasto de S/ 85, pero el comprobante presenta un importe de S/ 120, el agente identifica una inconsistencia entre el importe declarado y el importe percibido.

De manera similar, si el audio explica que el gasto corresponde a transporte, pero el comprobante contiene información relacionada con otra categoría, el agente puede señalar la contradicción para su revisión.

El agente comunica estas diferencias sin inventar información ni concluir automáticamente que existe una conducta fraudulenta.


## 8. ¿Está listo para producción?
FinGuard AI constituye un prototipo funcional por lo que todavía no se considera listo para un entorno de producción.

Entre sus principales limitaciones:
- Seguridad: es necesario implementar autenticación, autorización por roles y controles de acceso a las solicitudes y evidencias.
- Confiabilidad: el servicio Gemini puede presentar errores temporales de disponibilidad, como respuestas HTTP 503.
- Observabilidad: se requiere implementar métricas, registros estructurados y monitoreo de errores.
- Escalabilidad: SQLite es suficiente para el prototipo, pero una aplicación empresarial podría requerir una base de datos como PostgreSQL.
- Gestión de archivos: se necesita almacenamiento seguro de evidencias, políticas de retención y controles de acceso.
- Validación: se requiere ampliar las pruebas automatizadas y realizar evaluaciones sistemáticas de precisión del agente.
- Auditoría: sería conveniente mantener un historial completo de las decisiones humanas y modificaciones realizadas.

## 10. Uso de inteligencia artificial durante el desarrollo
Durante el desarrollo de FinGuard AI se utilizaron herramientas de inteligencia artificial como apoyo para la implementación, resolución de problemas y comprensión de tecnologías.

Su utilización incluyó:
- Diseño de arquitectura: apoyo para definir la separación entre frontend, backend, agente, herramientas y persistencia.
- Desarrollo del backend: asistencia en la implementación de endpoints con FastAPI, modelos de datos con SQLAlchemy y validaciones mediante Pydantic.
- Integración multimodal: apoyo para integrar Gemini y estructurar las respuestas del modelo.
- Desarrollo del frontend: asistencia en la implementación de componentes React, TypeScript y comunicación con el backend mediante Axios.
- Depuración: análisis de errores durante la configuración de dependencias, conexión entre componentes y ejecución de la aplicación.
- Documentación: apoyo para organizar la arquitectura, explicar las decisiones técnicas y estructurar el informe.
La inteligencia artificial se utilizó como herramienta de asistencia durante el desarrollo, pero fue necesario revisar, adaptar y ejecutar las soluciones propuestas para comprobar su funcionamiento.
