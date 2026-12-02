
# FinGuard AI

Sistema inteligente para revisar solicitudes de reembolso de gastos empresariales.

## Identificación del caso

- CASO_ID: C-06
- SEMILLA: 6529

## Problema

Los gerentes financieros necesitan revisar solicitudes de reembolso y verificar que los importes declarados coincidan con las evidencias presentadas y las políticas de la empresa.

## Objetivo

Desarrollar un agente de IA que analice imágenes, audio y datos estructurados para identificar inconsistencias y recomendar decisiones al gerente financiero.

## Usuarios

- Empleado: presenta solicitudes de reembolso.
- Analista financiero: revisa las solicitudes.
- Gerente financiero: autoriza o rechaza acciones.

## Tecnologías

- Frontend: React + TypeScript + Vite
- Backend: Python + FastAPI
- Base de datos: SQLite
- Modelo de IA: Google Gemini

## Arquitectura

El frontend se comunica con el backend mediante una API REST. El backend coordina el agente, procesa evidencias, consulta herramientas y gestiona las aprobaciones humanas.
