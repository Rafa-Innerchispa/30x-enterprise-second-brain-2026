# Mini Challenge: Retrospectiva Técnica — Funcionalidades Descartadas para Cumplir el Plazo

> **Proyecto:** Belo Agentic Finance Guardian & Enterprise Second Brain  
> **Participante:** InnerChispa AI Labs (`Rafa-Innerchispa`)  
> **Verticales:** Finanzas Agénticas & Gestión del Conocimiento  
> **Estado de Verificación:** ANÁLISIS RETROSPECTIVO DE INGENIERÍA  
> **Puntos Potenciales Estimados:** 150 pts  

---

## 1. Principio Rector: Entregar Software Real y Confiable

En un hackathon de tiempo estricto, la diferencia entre un prototipo roto y un producto comercial desplegable radica en la disciplina de alcance (*scope discipline*). InnerChispa priorizó la estabilidad, la gobernanza verificable y la reproducibilidad matemática de las pruebas sobre características superfluas o inestables.

---

## 2. Matriz de Decisiones Técnicas y Funcionalidades Descartadas

| Funcionalidad Inicialmente Considerada | Decisión | Motivo Técnico / Causa de Descarte | Alternativa Implementada (Estable y Segura) |
|---|---|---|---|
| **Transacciones Reales en Arbitrum Mainnet con Llaves Privadas** | **DESCARTADA** | Riesgo de seguridad inaceptable: un asistente financiero en etapa de hackathon no debe almacenar claves privadas ni firmar transacciones con fondos reales sin auditorías formales de contratos inteligentes. | **Modo Simulado (`MOCK_SANDBOX`):** Saldos y contratos operan en entorno aislado, consumiendo precios reales pero sin riesgo de pérdida de capital. |
| **Swaps Automatizados en Piscinas Curve en Vivo vía Web3 RPC** | **DESCARTADA** | La latencia variable de los nodos RPC públicos de Arbitrum y los riesgos de *rate-limiting* o *slippage* durante las pruebas en vivo podían causar timeouts en la demo. | **Cotizaciones Estimadas de Piscinas:** Consulta determinista basada en el registro verificable de piscinas oficiales de Curve en Arbitrum One. |
| **Conexiones Persistentes WebSockets para el Frontend** | **DESCARTADA** | Fragilidad en proxies inversos de red local, reconexiones ruidosas y dificultad para testeo determinista en pruebas unitarias headless. | **Arquitectura HTTP REST Idempotente:** Endpoints rápidos con claves de idempotencia (`idempotency_key`) que garantizan que una solicitud repetida jamás altere dos veces el balance. |
| **Ingesta de Documentos Binarios Complejos (PDF/DOCX/OCR)** | **DESCARTADA** | Las librerías de parsing OCR introducen pesos excesivos, lentitud en inferencia y potenciales errores de extracción que contaminan las citas textuales. | **Slicing Canónico de Markdown:** Fragmentación estructurada por títulos (`#`, `##`) con hashing SHA-256 determinista de 64 caracteres por bloque. |
| **Base de Datos Multi-Tenant en Nube (PostgreSQL / MongoDB Cloud)** | **DESCARTADA** | Dependencia externa innecesaria que introduce latencia de red y riesgo de fallas de conectividad durante la evaluación del jurado. | **Local-First Cryptographic Ledger:** Libro en memoria sellado matemáticamente con verificación instantánea de integridad y persistencia de eventos JSON. |

---

## 3. Lecciones Aprendidas

1. **La simplicidad arquitectónica vence a la complejidad:** Reemplazar WebSockets por REST determinista redujo los errores de sincronización visual a cero.
2. **La gobernanza antes que la autonomía ciega:** Incorporar la aprobación humana (HITL) no fue una limitación técnica, sino la característica más valorada para dar confianza institucional al producto.
3. **Soberanía del hardware:** Ejecutar Qwen 30B en el servidor AMD ROCm local permitió iterar cientos de pruebas sin preocuparse por costos de tokens o límites de cuota de APIs externas.
