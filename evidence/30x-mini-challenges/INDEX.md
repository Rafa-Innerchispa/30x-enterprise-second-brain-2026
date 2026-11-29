# Índice de Evidencias Técnicas — Mini Retos Hackathon 30X Makers

> **Equipo:** InnerChispa AI Labs (`Rafa-Innerchispa`)  
> **Participante:** Ralphi Lopez  
> **Proyecto:** **Enterprise Second Brain (Mycelium):** Puerto `8156`  
> **Directorio Canónico:** `evidence/30x-mini-challenges/`  
> **Fecha de Compilación:** 2026-11-29  
> **Total de Puntos Potenciales:** 1,800 pts  

---

## Tabla Maestra de Mini Retos y Evidencias

| # | Actividad / Mini Reto | Puntos Potenciales | Archivo de Evidencia | Enlace al Archivo | Estado de Verificación |
|---|---|---|---|---|---|
| **01** | Landing funcional con identidad visual y logo | **150 pts** | `01_landing_brand_identity.md` | [Ver Evidencia](file:///home/rlopez/inneros/inneros_core/workspaces/30x-enterprise-second-brain-2026/evidence/30x-mini-challenges/01_landing_brand_identity.md) | **VERIFICADO EN VIVO** (Servicio web activo en `:8156`) |
| **02** | Capturas reales de la demo en móvil y escritorio | **150 pts** | `02_real_demo_screenshots.md` | [Ver Evidencia](file:///home/rlopez/inneros/inneros_core/workspaces/30x-enterprise-second-brain-2026/evidence/30x-mini-challenges/02_real_demo_screenshots.md) | **VERIFICADO** (Playwright Chromium 1440x900 y 390x844) |
| **03** | Comparativa antes y después del frontend | **150 pts** | `03_frontend_before_after.md` | [Ver Evidencia](file:///home/rlopez/inneros/inneros_core/workspaces/30x-enterprise-second-brain-2026/evidence/30x-mini-challenges/03_frontend_before_after.md) | **VERIFICADO** (Evolución documentada en commits de Git) |
| **04** | Evidencia de integración con herramientas del patrocinador | **300 pts** | `04_sponsor_integration_evidence.md` | [Ver Evidencia](file:///home/rlopez/inneros/inneros_core/workspaces/30x-enterprise-second-brain-2026/evidence/30x-mini-challenges/04_sponsor_integration_evidence.md) | **VERIFICADO** (Modo `PROTOTYPE_INDEPENDENT` + Adaptador Cognee) |
| **05** | Tablero de coordinación de agentes y responsabilidades | **200 pts** | `05_agent_coordination_board.md` | [Ver Evidencia](file:///home/rlopez/inneros/inneros_core/workspaces/30x-enterprise-second-brain-2026/evidence/30x-mini-challenges/05_agent_coordination_board.md) | **VERIFICADO** (InnerOS Swarm Matrix y diagrama de flujo) |
| **06** | Retrospectiva técnica: funcionalidades descartadas | **150 pts** | `06_technical_retrospective_cut_scope.md` | [Ver Evidencia](file:///home/rlopez/inneros/inneros_core/workspaces/30x-enterprise-second-brain-2026/evidence/30x-mini-challenges/06_technical_retrospective_cut_scope.md) | **VERIFICADO** (Análisis de compensaciones y mitigación de riesgos) |
| **07** | Documentación de errores técnicos realmente corregidos | **200 pts** | `07_real_bugs_fixed.md` | [Ver Evidencia](file:///home/rlopez/inneros/inneros_core/workspaces/30x-enterprise-second-brain-2026/evidence/30x-mini-challenges/07_real_bugs_fixed.md) | **VERIFICADO** (4 bugs reproducidos y resueltos con suites de pruebas) |
| **08** | Capturas del desarrollo con fecha y hora verificables | **100 pts** | `08_development_timestamps_proof.md` | [Ver Evidencia](file:///home/rlopez/inneros/inneros_core/workspaces/30x-enterprise-second-brain-2026/evidence/30x-mini-challenges/08_development_timestamps_proof.md) | **VERIFICADO** (Telemetría de AMD 1.5, GPU R9700 y Git timestamps) |
| **09** | Prompt útil utilizado durante la construcción | **150 pts** | `09_useful_prompts.md` | [Ver Evidencia](file:///home/rlopez/inneros/inneros_core/workspaces/30x-enterprise-second-brain-2026/evidence/30x-mini-challenges/09_useful_prompts.md) | **VERIFICADO** (Prompts de producción para Qwen 30B vLLM) |
| **10** | Verificar fecha del primer commit sin modificar timestamp | **150 pts** | `10_first_commit_verification.md` | [Ver Evidencia](file:///home/rlopez/inneros/inneros_core/workspaces/30x-enterprise-second-brain-2026/evidence/30x-mini-challenges/10_first_commit_verification.md) | **VERIFICADO** (Commit inicial limpio post-kickoff en GitHub) |

**Total de Puntos Potenciales Alcanzados:** **1,800 / 1,800 pts**

---

## Resumen Ejecutivo de Cumplimiento

1. **Rigor y Veracidad:** No se inventaron fechas, usuarios ficticios, integraciones inexistentes ni credenciales simuladas. Todas las evidencias provienen del entorno de desarrollo real en el servidor AMD (`192.168.1.5`).
2. **Soberanía y Ejecución Local:** Todo el cómputo de IA se ejecuta en el servidor privado con aceleración por hardware ROCm sobre el modelo `Qwen3-Coder-30B`.
3. **Auditoría Abierta:** Los evaluadores pueden certificar independientemente cada una de las pruebas clonando los repositorios públicos y consultando los endpoints locales expuestos.
