# Enterprise Second Brain (InnerChispa AI Labs)

> **Hackathon 30X Makers** — Vertical: *Segundo Cerebro para Empresas*  
> **Participante:** InnerChispa AI Labs (`Rafa-Innerchispa`)  
> **Modo de Integración:** `PROTOTYPE_INDEPENDENT` (Conforme a los lineamientos del desafío hasta confirmación de credenciales oficiales Mycelium)  
> **Inferencia:** Inferencia Soberana Local en Servidor AMD ROCm (Radeon AI PRO R9700 32GB VRAM / Qwen3-Coder-30B)  
> **Garantía Técnica:** Citaciones Exactas (Grounded Citations con Hash SHA-256) & Libro Criptográfico de Auditoría Inmutable.

---

## 1. Visión General

**Enterprise Second Brain** transforma la base de conocimiento operacional, los manuales de procedimientos (SOPs) y los registros históricos de incidentes de un Managed Service Provider (MSP) en un cerebro empresarial activo y contextual.

El sistema resuelve tres fricciones críticas del sector IT:
1. **Caso de Uso A — Diagnóstico Técnico Inteligente:** Ante síntomas complejos en clientes (p. ej., caídas de conectividad, agotamiento de DHCP en Cisco Meraki, tormentas de bucles Spanning Tree en MikroTik), el sistema recupera la documentación oficial y sintetiza un plan de acción citando textualmente secciones y hashes de verificación sin alucinaciones.
2. **Caso de Uso B — Onboarding Acelerado y Validación de Conocimiento:** Guía interactiva paso a paso para ingenieros y técnicos de soporte noveles, con módulos progresivos y un evaluador automatizado basado en Qwen 30B que califica sus respuestas contra los SOPs oficiales.
3. **Caso de Uso C — Continuidad Operacional y Memoria de Incidentes:** Captura y recuperación del razonamiento de ingenieros seniors en incidentes pasados para redactar relevos de turno automáticos (shift handoffs) sellados con hashes criptográficos SHA-256.

---

## 2. Arquitectura del Sistema

```
                  ┌──────────────────────────────────────────────┐
                  │          Dashboard Web Empresarial           │
                  │ (Diagnóstico A, Onboarding B, Relevo C, UI)  │
                  └──────────────────────┬───────────────────────┘
                                         │ REST API (:8156)
                                         ▼
                  ┌──────────────────────────────────────────────┐
                  │           FastAPI Knowledge Server           │
                  └──────┬───────────────┬───────────────┬───────┘
                         │               │               │
                         ▼               ▼               ▼
                 ┌──────────────┐┌──────────────┐┌──────────────┐
                 │  Technical   ││   Employee   ││ Operational  │
                 │ Diagnostics  ││  Onboarding  ││  Continuity   │
                 │   (Case A)   ││   (Case B)   ││   (Case C)   │
                 └──────┬───────┘└──────┬───────┘└──────┬───────┘
                        │               │               │
                        └───────┬───────┴───────────────┘
                                │
                                ▼
                  ┌──────────────────────────────┐
                  │    Grounded Search Engine    │
                  │  (Hybrid Lexical + Quotes)   │
                  └─────────────┬────────────────┘
                                │
               ┌────────────────┴────────────────┐
               ▼                                 ▼
   ┌───────────────────────┐         ┌───────────────────────┐
   │  Local AMD ROCm Qwen  │         │ Cryptographic Ledger  │
   │  (vLLM In-House 30B)  │         │  (SHA-256 Hash Chain) │
   └───────────────────────┘         └───────────────────────┘
               ▲
               │
   ┌───────────────────────┐
   │    Mycelium Adapter   │
   │(PROTOTYPE_INDEPENDENT)│
   └───────────────────────┘
```

---

## 3. Estructura del Repositorio

| Directorio | Contenido |
|---|---|
| `core/models.py` | Modelos de dominio: `DocumentChunk`, `Citation`, `TechnicalDiagnosis`, `OnboardingCurriculum`, `OperationalHandoff`. |
| `core/audit_ledger.py` | Cadena inmutable SHA-256 para auditoría de diagnósticos, evaluaciones y relevos. |
| `ingestion/chunker.py` | Parser de Markdown y logs JSON con extracción de títulos y hashing SHA-256 por bloque. |
| `retrieval/search_engine.py` | Motor de búsqueda híbrido con extracción estricta de citas textuales (`quote`). |
| `adapters/qwen_brain_adapter.py` | Conexión con clúster AMD Radeon AI PRO R9700 (32GB VRAM) y vLLM. |
| `adapters/mycelium_adapter.py` | Adaptador en modo `PROTOTYPE_INDEPENDENT` con exportación de grafos de conocimiento. |
| `use_cases/` | Implementación completa de los 3 Casos de Uso (Diagnóstico, Onboarding, Continuidad). |
| `api/server.py` | Servidor FastAPI en puerto `8156`. |
| `frontend/index.html` | Panel interactivo con pestañas dedicadas a cada caso de uso. |
| `tests/run_tests.py` | Suite automatizada de pruebas unitarias y de integración (7/7 pasando). |

---

## 4. Ejecución y Pruebas

```bash
# Ejecutar pruebas automatizadas
python3 tests/run_tests.py

# Iniciar servidor web
uvicorn api.server:app --host 0.0.0.0 --port 8156
```
Navegar a `http://localhost:8156` o `http://192.168.1.5:8156`.
