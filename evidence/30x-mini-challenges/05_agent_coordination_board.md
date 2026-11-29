# Mini Challenge: Tablero de Coordinación de Agentes y Responsabilidades

> **Proyecto:** Belo Agentic Finance Guardian & Enterprise Second Brain  
> **Participante:** InnerChispa AI Labs (`Rafa-Innerchispa`)  
> **Sistema de Coordinación:** InnerOS Multi-Agent Swarm / Dev Backlog  
> **Estado de Verificación:** MATRIZ OPERACIONAL EN PRODUCCIÓN  
> **Puntos Potenciales Estimados:** 200 pts  

---

## 1. Matriz de Roles y Responsabilidades del Swarm

Para ejecutar ambos proyectos de forma simultánea y cumplir los plazos del hackathon sin colisiones de código ni degradación de calidad, InnerChispa desplegó un equipo de agentes especializados bajo la orquestación central de InnerOS:

| Rol de Agente | Componente / Servicio | Modelo / Runtime | Responsabilidad Específica | Invariante de Seguridad Asignado |
|---|---|---|---|---|
| **Lead System Architect** | Orquestador Global (`Antigravity`) | Gemini 3.8 / InnerOS Spine | Planificación de sprints, arquitectura de software, sincronización Git y cumplimiento de plazos. | Prohibición de duplicar tareas o introducir código no auditado. |
| **Financial Risk & Policy Agent** | `agents/risk_policy_agent.py` | Motor determinista Python | Validación matemática de balances, topes de gasto (max 50%) y reservas tributarias mínimas (min 15%). | Bloqueo automático ante violación de invariantes financieros. |
| **Local Sovereign AI Copilot** | `adapters/qwen_adapter.py` | Qwen3-Coder-30B (AMD ROCm / vLLM) | Razonamiento cualitativo, asesoramiento para freelancers, explicaciones en lenguaje natural. | Solo lectura; no puede mutar balances ni firmar cheques sin HITL. |
| **Grounded Retrieval Agent** | `retrieval/search_engine.py` | BM25 + SHA-256 Chunk Slicer | Búsqueda contextual de SOPs y extracción de citas textuales exactas con hash de bloque. | Cero alucinaciones: si no existe en los SOPs, responder insuficiencia. |
| **Cryptographic Ledger Guard** | `core/audit_ledger.py` | Hashing SHA-256 encadenado | Inmutabilidad contable, serialización segura y detección inmediata de alteraciones. | Cualquier modificación de un bloque invalida toda la cadena posterior. |
| **Visual QA Auditor** | `scripts/browser_proof.py` | Playwright Chromium Headless | Renderizado en viewports Desktop (1440x900) y Mobile (390x844), verificación de layout. | Cero tolerancia a desbordamiento horizontal (`overflow_px == 0`). |
| **Human Operator (HITL)** | Interfaz Web / Dashboard | Operador Humano | Autorización manual explícita de propuestas presupuestarias. | Ninguna transferencia simulada procede sin firma humana. |

---

## 2. Diagrama de Flujo de Coordinación

```
                        ┌───────────────────────────────┐
                        │      Ingreso de Solicitud     │
                        │    (Inflow $1,500 USDC / SOP) │
                        └───────────────┬───────────────┘
                                        │
                                        ▼
                        ┌───────────────────────────────┐
                        │     Lead System Architect     │
                        │     (Despacho de Tareas)      │
                        └───────┬───────────────┬───────┘
                                │               │
                ┌───────────────┘               └───────────────┐
                ▼                                               ▼
┌───────────────────────────────┐               ┌───────────────────────────────┐
│  Financial Risk Agent         │               │  Grounded Retrieval Agent     │
│  - Chequeo de invariantes     │               │  - Búsqueda de SOPs           │
│  - Reserva tributaria (20%)   │               │  - Hashing SHA-256 de chunks  │
└───────────────┬───────────────┘               └───────────────┬───────────────┘
                │                                               │
                └───────────────┬───────────────────────────────┘
                                │
                                ▼
                ┌───────────────────────────────┐
                │   Local Qwen 30B (ROCm)       │
                │   - Síntesis de la propuesta  │
                │   - Asesoramiento contextual  │
                └───────────────┬───────────────┘
                                │
                                ▼
                ┌───────────────────────────────┐
                │   Human-in-the-Loop (HITL)    │
                │   [ ¿Autorizar Asignación? ]  │
                └───────┬───────────────┬───────┘
                        │               │
             [ APROBAR ]│               │[ RECHAZAR ]
                        ▼               ▼
        ┌──────────────────────┐ ┌──────────────────────┐
        │ Ledger Criptográfico │ │ Registro de Rechazo  │
        │ SHA-256 Sellado      │ │ en Bitácora Auditada │
        └──────────────────────┘ └──────────────────────┘
```

---

## 3. Registro de Eventos del Swarm

Todas las decisiones y despachos entre agentes quedan registrados en el bus de eventos de InnerOS, garantizando trazabilidad completa de cada acción durante el desarrollo y la ejecución de la prueba.
