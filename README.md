# Enterprise Second Brain (InnerChispa AI Labs)

> **Hackathon 30X Makers** — Vertical: *Segundo Cerebro para Empresas & Gestión del Conocimiento*  
> **Participante:** InnerChispa AI Labs (`Rafa-Innerchispa`)  
> **Modo de Integración:** `PROTOTYPE_INDEPENDENT` (Conforme a los lineamientos del desafío hasta confirmación de credenciales oficiales Mycelium)  
> **Inferencia Local Soberana:** Servidor AMD ROCm (Radeon AI PRO R9700 32GB VRAM / Qwen3-Coder-30B)  
> **Garantía Técnica:** Citaciones Exactas (Grounded Citations con Hash SHA-256) & Libro Criptográfico de Auditoría Inmutable.  
> **Puerto Productivo:** `8156`

---

## 1. Visión General

**Enterprise Second Brain** transforma la base de conocimiento operacional, los manuales de procedimientos (SOPs), las guías de infraestructura y los registros históricos de incidentes de un Managed Service Provider (MSP) en un cerebro empresarial activo, verificado y contextual.

Diseñado bajo la estética de herramientas empresariales de alto rendimiento (Linear / Notion / Vercel en Dark Mode `#0B0B16`), el sistema mitiga activamente las alucinaciones de la IA corporativa mediante dos garantías de alta fidelidad:
1. **Citaciones Basadas en Evidencias (Grounded Citations):** Cada respuesta, diagnóstico o recomendación técnica va obligatoriamente acompañada de su cita textual exacta (`quote`) y el hash SHA-256 de 64 caracteres del fragmento canónico fuente.
2. **Rechazo Seguro por Insuficiencia:** Si la información solicitada no se encuentra explícitamente en el corpus corporativo validado, el modelo responde unívocamente indicando información insuficiente en lugar de inventar configuraciones de red o comandos de soporte.

---

## 2. Los Tres Casos de Uso Críticos del MSP

### Caso de Uso A — Diagnóstico Técnico Inteligente
Ante fallas complejas de clientes (por ejemplo: tormentas de bucles Spanning Tree en MikroTik RouterOS, agotamiento de subredes DHCP en switches Cisco Meraki MS-series, o interrupciones de túneles VPN IPsec en AWS VPC):
- El motor recupera los fragmentos pertinentes de los SOPs oficiales de la compañía.
- Genera un plan de mitigación en 4 pasos estructurados: *Causa Raíz Probable*, *Acción Inmediata*, *Comando de Verificación*, y *Procedimiento de Rollback*.
- Enlaza cada paso a su cita canónica con hash SHA-256 verificable.

### Caso de Uso B — Onboarding Acelerado y Evaluación Automatizada
Reduce el tiempo de integración de nuevos ingenieros de soporte de semanas a días:
- Currículo estructurado en 3 fases: *Fundamentos de Red y Topologías*, *Protocolos de Escalado y Sev-1*, y *Resolución de Incidentes Avanzados*.
- Evaluador automatizado impulsado por Qwen 30B que califica interactivamente las respuestas del postulante contra los criterios de evaluación del SOP, otorgando puntaje porcentual (0-100%), feedback constructivo y dictamen (`APROBADO` / `REINTENTAR`).

### Caso de Uso C — Continuidad Operacional y Relevo de Turno (Shift Handoff)
Resuelve la fuga de contexto entre turnos de guardia 24/7:
- Agrega tickets resueltos, incidentes abiertos y notas de guardia.
- Redacta el informe de relevo estructurado (*Incidentes Abiertos*, *Acciones Pendientes*, *Sistemas en Monitoreo Reforzado*).
- Registra el relevo en el **Audit Ledger SHA-256**, garantizando trazabilidad total e integridad verificable mediante SHA-256.

---

## 3. Navegación del SaaS (9 Secciones)

El frontend web interactivo (servido en `http://192.168.1.5:8156/`) cuenta con 9 secciones completas:

1. **Overview (Dashboard de Mando):** Métricas clave en tiempo real: volumen de chunks indexados, precisión de citaciones (100%), diagnósticos ejecutados, índice de aprobación de onboarding y estado de salud del clúster ROCm.
2. **Ask Your Brain:** Asistente conversacional con recuperación RAG fundamentada, selector de temperatura y visualización interactiva de citas con hashes SHA-256.
3. **Knowledge Base:** Explorador dinámico de manuales, runbooks y SOPs empresariales, con desglose bloque por bloque y verificación matemática de integridad.
4. **Knowledge Graph:** Grafo semántico interactivo renderizado en SVG que visualiza las relaciones bidireccionales entre procedimientos (SOPs), tecnologías (Cisco, MikroTik, AWS) e incidentes resueltos.
5. **Technical Diagnostics (Caso A):** Módulo de análisis forense y resolución de fallas con consola de incidentes en vivo.
6. **Employee Onboarding (Caso B):** Academia interactiva de capacitación con cuestionarios evaluados en tiempo real por el modelo local.
7. **Operational Handoff (Caso C):** Generador de actas de cambio de turno con firma criptográfica.
8. **Memory (Cognee Pipeline):** Adaptador de memoria semántica y cognitiva para ingestión jerárquica de conocimiento empresarial.
9. **Integrations & InnerOS:** Bus de eventos bidireccional y manifiesto de capacidades para integración con el ecosistema corporativo.

---

## 4. Arquitectura Técnica

```
                  ┌──────────────────────────────────────────────┐
                  │          Dashboard Web SaaS (:8156)          │
                  │ Linear / Notion Dark Mode (#0B0B16 & #8B5CF6)│
                  └──────────────────────┬───────────────────────┘
                                         │ REST API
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
                  │   Exact Quotes + SHA256 Chunks│
                  └─────────────┬────────────────┘
                                │
               ┌────────────────┴────────────────┐
               ▼                                 ▼
   ┌───────────────────────┐         ┌───────────────────────┐
   │  Local AMD ROCm Qwen  │         │ Cryptographic Ledger  │
   │  (vLLM In-House 30B)  │         │  (SHA-256 Hash Chain) │
   └───────────────────────┘         └───────────────────────┘
               ▲                                 ▲
               │                                 │
   ┌───────────────────────┐         ┌───────────────────────┐
   │    Mycelium Adapter   │         │    InnerOS Bus        │
   │(PROTOTYPE_INDEPENDENT)│         │ (Cross-Event Ingest)  │
   └───────────────────────┘         └───────────────────────┘
```

---

## 5. Integración con Mycelium (Transparencia Total)

Conforme a las pautas del Hackathon 30X Makers:
- El proyecto opera en modo `PROTOTYPE_INDEPENDENT`.
- Implementa un adaptador de abstracción desacoplado (`adapters/mycelium_adapter.py`) que replica el esquema de almacenamiento de grafos y entidades de Mycelium.
- Permite la migración inmediata hacia las credenciales de producción de Mycelium una vez sean provistas, sin requerir cambios arquitectónicos en los módulos de negocio.

---

## 6. Integración Privada InnerOS (Cross-Event Bridge)

Enterprise Second Brain se conecta nativamente al bus de eventos corporativo de InnerOS:
- **Manifiesto:** `GET /api/inneros/manifest` expone metadatos de interoperabilidad, hooks de ingestión y capacidades cognitivas.
- **Ingestión Cruzada Verificada:** El sistema ingiere eventos del **Agentic Finance Guardian** (`FINANCE_INFLOW_DISTRIBUTED`) transformándolos en conocimiento operativo indexado para consultas financieras sin contaminación de datos ni fuga de credenciales.

---

## 7. Pruebas Automatizadas Verificadas

La suite completa en `tests/run_tests.py` ejecuta 7 suites de validación técnica:
1. `test_chunk_hashing_and_metadata`: Hashing SHA-256 determinista de bloques Markdown.
2. `test_grounded_search_and_citations`: Extracción estricta de citas textuales y cálculo de relevancia.
3. `test_insufficient_information_handling`: Rechazo seguro ante consultas fuera del corpus.
4. `test_case_a_technical_diagnostics`: Diagnóstico estructurado de incidentes de red.
5. `test_case_b_onboarding_and_quiz_evaluation`: Evaluación automatizada de respuestas técnicas.
6. `test_case_c_shift_handoff`: Consolidación y sellado de relevos de turno.
7. `test_audit_ledger_tampering_detection`: Detección matemática de manipulación en el libro de auditoría.

Resultado verificado:
```
Ran 7 tests in 13.741s — OK (All tests passed)
```

---

## 8. Pitch Script (60 - 90 Segundos)

> *"En las empresas de tecnología y soporte de IT, el conocimiento más valioso vive disperso en la cabeza de los ingenieros más experimentados o enterrado en cientos de páginas de manuales que nadie lee durante una crisis.*
>
> *Presentamos Enterprise Second Brain, desarrollado por InnerChispa AI Labs para el Hackathon 30X Makers.*
>
> *No es simplemente otro chat corporativo: es un motor de gestión del conocimiento de grado de misión crítica. Cuando ocurre un incidente de red, nuestro motor diagnostica la falla en segundos citando textualmente el manual oficial con un hash criptográfico SHA-256 que permite verificar la fuente con total fidelidad. Si el sistema no sabe la respuesta, lo declara con total transparencia en vez de arriesgar la infraestructura del cliente.*
>
> *Además, resuelve la rotación de personal mediante una academia interactiva que evalúa automáticamente a los nuevos técnicos contra los manuales oficiales, y genera relevos de turno auditables entre guardias de soporte.*
>
> *Todo se ejecuta de forma 100% soberana y privada en nuestro servidor AMD local con Qwen 30B, integrado a través de una arquitectura desacoplada lista para conectarse a Mycelium y al bus operacional de InnerOS. Conocimiento verificado con citas textuales rigurosas y total soberanía corporativa."*

---

## 9. Despliegue y Ejecución Local

```bash
# 1. Crear entorno virtual
python3 -m venv .venv && source .venv/bin/activate

# 2. Instalar dependencias
pip install fastapi uvicorn requests playwright

# 3. Iniciar el servidor SaaS en el puerto 8156
uvicorn api.server:app --host 0.0.0.0 --port 8156
```
Acceso Web: `http://localhost:8156` o `http://192.168.1.5:8156`.
