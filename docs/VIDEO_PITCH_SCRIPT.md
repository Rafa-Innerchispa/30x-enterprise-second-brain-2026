# Guion de Pitch y Guía Visual — Video Demostrativo (3 Minutos)
## Agentic Finance Guardian — Belo & Twin Stablecoins
**Hackathon 30X Makers | InnerChispa AI Labs**

---

### Ficha Técnica del Video
- **Duración Máxima:** 3:00 minutos (180 segundos).
- **Formato:** Video en 1080p 60fps con captura de pantalla y cámara frontal del presentador (PiP en esquina inferior derecha).
- **Entorno en Vivo:** Host AMD `ralfiia-amd` (Radeon AI PRO R9700 32GB), Qwen3-Coder-30B local vLLM, API Pública Belo y Arbitrum One Twin Tokens.
- **URL Demostración:** `https://finance-guardian.pcdoctor.ai` (o `http://192.168.1.5:8155`).

---

### Cronograma y Guion Minuto a Minuto

#### Bloque 1: El Problema en Latinoamérica y la Solución Agéntica (0:00 – 0:45)
- **Visual Cues:**
  - `[0:00 - 0:15]` Presentador a cámara completa. Título inferior: *InnerChispa AI Labs — Agentic Finance Guardian*.
  - `[0:15 - 0:45]` Transición a pantalla compartida: Landing page de `finance-guardian.pcdoctor.ai` mostrando el encabezado con el badge *Belo MCP Integration · Twin Stablecoins (Arbitrum One)* y el indicador *Sovereign Local Inference*.
- **Voz en Off / Presentador:**
  > "Para los freelancers y pymes en Latinoamérica, cobrar honorarios del exterior en moneda dura es solo la mitad de la batalla. El verdadero dolor de cabeza es gestionar el tipo de cambio diario, pagar gastos corrientes en moneda local sin perder liquidez, y no caer en la tentación de gastar los ahorros.
  > 
  > Para resolver esto creamos **Agentic Finance Guardian**: un copiloto financiero autónomo y soberano construido para el ecosistema **Belo**, impulsado por las nuevas **Twin Stablecoins** y gobernado por agentes de IA locales con estricto control humano."

---

#### Bloque 2: Arquitectura Soberana y Hardware Real (0:45 – 1:35)
- **Visual Cues:**
  - `[0:45 - 1:10]` Scroll hacia la sección *Architecture & Topology*: destacar la tarjeta de *AMD Radeon AI PRO R9700 (32GB)* y *vLLM Qwen3-Coder-30B* (`uptime > 7,000s`).
  - `[1:10 - 1:35]` Mostrar la barra de cotizaciones en vivo consultando la API pública de Belo (`api.belo.app/public/price`) y la tabla de **Twin Stablecoins** registradas con Chain ID 42161 (`ARGt`, `BRAt`, `COLt`, `PERt`, `MEXt`).
- **Voz en Off / Presentador:**
  > "A diferencia de soluciones que envían datos bancarios confidenciales a nubes de terceros, nuestro motor corre íntegramente de forma soberana sobre hardware **AMD Radeon AI PRO** con **vLLM** ejecutando **Qwen3-Coder-30B** en inferencia local.
  >
  > Integramos en tiempo real los precios oficiales de Belo para monitorear paridades cambiarias, e incorporamos el registro canónico de Twin Tokens en Arbitrum One con identificación estricta por Chain ID más dirección y 18 decimales normalizados."

---

#### Bloque 3: Demostración en Vivo — Flujo Transfronterizo y Gobernanza HITL (1:35 – 2:30)
- **Visual Cues:**
  - `[1:35 - 1:55]` Hacer clic en el simulador de ingreso: Ingresar `$2,500 USD` de un cliente internacional con destino Argentina (`ARGt`). Presionar el botón *Ejecutar Asignación Disciplinada*.
  - `[1:55 - 2:15]` Mostrar cómo el agente distribuye automáticamente el capital: 40% a gastos corrientes en `ARGt`, 30% a ahorro en moneda dura, 20% a reserva fiscal y 10% a fondo de emergencia. 
  - `[2:15 - 2:30]` Mostrar la alerta de la política de riesgo (Human-in-the-Loop) requiriendo firma/aprobación. Hacer clic en *Aprobar Propuesta* y abrir el **Libro Criptográfico de Auditoría SHA-256** verificando el hash del bloque recién minado.
- **Voz en Off / Presentador:**
  > "Veámoslo en acción. Un freelancer recibe dos mil quinientos dólares. Nuestro agente de asignación de ingresos calcula de inmediato la distribución disciplinada: convierte automáticamente el 40% a Twin Token ARGt para cubrir gastos corrientes de este mes según la cotización en vivo de Belo, reserva el 30% en moneda dura, y aparta provisiones fiscales y fondo de emergencia.
  >
  > Ninguna operación se ejecuta a ciegas: el **Risk Policy Agent** verifica invariantes de solvencia y piso de liquidez, exige confirmación humana, y cada transición queda sellada criptográficamente en un libro de auditoría SHA-256 inmutable."

---

#### Bloque 4: Integración con Enterprise Second Brain y Cierre (2:30 – 3:00)
- **Visual Cues:**
  - `[2:30 - 2:45]` Cambiar rápidamente de pestaña a `https://second-brain.pcdoctor.ai` (Enterprise Second Brain) y mostrar en el feed de auditoría el evento cross-sistema emitido por Finance Guardian (`EVENT_FINANCIAL_REBALANCE`).
  - `[2:45 - 3:00]` Cámara principal al presentador. Mostrar los enlaces en pantalla: repositorios GitHub abiertos y URLs productivas.
- **Voz en Off / Presentador:**
  > "Además, los eventos de tesorería se sincronizan de forma cruzada con nuestro segundo producto del hackathon, **Enterprise Second Brain**, permitiendo que toda la organización mantenga memoria viva de sus decisiones financieras.
  >
  > Código abierto, infraestructura 100% soberana y listos para transformar las finanzas agénticas en Latinoamérica. Muchas gracias."

---

### Checklist de Preparación Previa a la Grabación
1. [x] Servidor FastAPI `30x-agentic-finance-guardian` activo en puerto 8155.
2. [x] Servidor FastAPI `30x-enterprise-second-brain-2026` activo en puerto 8156.
3. [x] Dominios Cloudflare HTTPS activos: `finance-guardian.pcdoctor.ai` y `second-brain.pcdoctor.ai`.
4. [x] Conexión local a Qwen3-Coder-30B en loopback `http://127.0.0.1:8000/v1` respondiendo.
5. [x] Feed de precios públicos de Belo respondiendo en `/api/belo-prices`.
6. [x] Capturas de respaldo en carpeta `docs/screenshots/` por si ocurre latencia de grabación.
