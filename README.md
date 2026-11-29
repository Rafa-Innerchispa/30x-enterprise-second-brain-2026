# Enterprise Second Brain — Mycelium Challenge
## Tu empresa sabe mucho. Ahora puede recordarlo.

> **Hackathon 30X Makers** — Reto Oficial: **MYCELIUM** (*Onboarding para un Área Empresarial y Tres Casos de Uso de Alto Valor*)  
> **Candidatura Oficial Única:** InnerChispa AI Labs (`Rafa-Innerchispa`)  
> **Vertical Seleccionada:** **OPERACIONES** (*IT Managed Service Providers, NOC & Soporte Tecnológico — Caso Inspirado en PC Doctor*)  
> **Persona Protagonista:** Nuevo **Responsable de Operaciones / Supervisor NOC** en su primer día.  
> **Demostración Pública:** [https://second-brain.pcdoctor.ai](https://second-brain.pcdoctor.ai)  
> **Host Soberano:** AMD 1.5 ROCm (`ralfiia-amd` — Radeon AI PRO R9700 32GB / Qwen3-Coder-30B local vLLM)  
> **Video Master Corporativo 1080p:** [`docs/enterprise_second_brain_pitch_1080p.mp4`](docs/enterprise_second_brain_pitch_1080p.mp4) (Playwright 1080p + Locución en español + Subtítulos sincronizados)  
> **Enlace Oficial YouTube (Pitch):** `[Enlace Unlisted YouTube Oficial - Pendiente de publicación por Rafael]` *(Respaldo maestro en repositorio)*  
> **Informe de Aceptación Release:** [`docs/FINAL_RELEASE_ACCEPTANCE.md`](docs/FINAL_RELEASE_ACCEPTANCE.md) — **12/12 Pruebas PASS**

---

## 1. Declaración de Integridad y Honestidad Técnica

En estricto cumplimiento de las normas del Hackathon 30X Makers y la ética técnica de InnerChispa AI Labs:
- **Naturaleza del Proyecto:** Prototipo funcional navegable e independiente desarrollado para el reto oficial no-code/prototipado de Mycelium.
- **Conectores y Adaptadores:** Identificados arquitectónicamente como `PROTOTYPE_INDEPENDENT` (no representan integración propietaria cerrada no autorizada).
- **Reducción de MTTR (40%):** Se define formalmente como **objetivo de diseño y meta operativa proyectada**, no como una métrica histórica auditada en producción.
- **Latencias de Inferencia Reales (Auditadas sobre AMD R9700 32GB / Qwen 30B):**
  - Diagnóstico en vivo de Cordy: **8.63 segundos**.
  - Evaluación técnica de Shiitake: **5.36 segundos**.
  - Generación y sellado de relevo NOC de Bolete: **8.16 segundos**.
- **Audit Ledger & Trazabilidad:** Implementado con encadenamiento de hashes criptográficos **SHA-256** para detección de alteraciones (*tamper-detecting*), sin atribuir inmutabilidad blockchain distribuida ni certificación legal externa.
- **Multitenancy:** Separación lógica a nivel de prototipo para demostración (*logical prototype separation*), no aislamiento multi-inquilino certificado SOC-2.
- **Seguridad & Privacidad:** Cero exposición de direcciones IP privadas, rutas internas de host, claves de API o datos personales reales.

---

## 2. Landing Cinematográfica (Estilo CreatorCore)

Inspirada en los patrones visuales y la tipografía editorial de [CreatorCore](https://creatorcore.ai), la plataforma incorpora una entrada de alto impacto para jurados y evaluadores:
- **Titular Editorial:**  
  *Tu empresa sabe mucho. Ahora puede recordarlo.*
- **Topología Interactiva en Vivo (Canvas 60fps):** Visualización de la malla neural de Mycelium conectando runbooks, telemetría, el núcleo de inferencia, los 4 agentes y el ledger verificable.
- **Presentación Visual de los Agentes:** Tarjetas dedicadas para **Cordy**, **Bolete** y **Shiitake** con accesos directos de 1 clic a sus casos de uso.
- **Acceso Inmediato:** Botón principal *"Comienza con tu segundo cerebro"* y botón secundario *"Explorar demostración"*.

---

## 3. Experiencia del Jurado: Recorrido Guiado en 5 Etapas

El sistema guía al evaluador en una secuencia fluida:
```
Landing ➔ 1. Entrevista de Rol ➔ 2. Mapa de Fuentes ➔ 3. Gobernanza & HITL ➔ 4. Agentes ➔ 5. Primer Día & Memoria
```

### A. Bienvenida y Entrevista de Rol
Calibra la empresa (*PC Doctor / MSP Tech Services*), departamento (*Operaciones / NOC*), cargo (*Responsable de Operaciones*), responsabilidades críticas y el objetivo de diseño de reducir el MTTR en un 40%.

### B. Mapa de Conocimiento (2 Fuentes Clave Recomendadas)
Siguiendo la guía oficial de [Primeros Pasos Mycelium](https://mycelium-ai.co/es/primeros-pasos), se conectan dos fuentes maestras:
1. **SOPs Técnicos Cisco & MikroTik** (Conectada · Solo lectura verificada · Hashes SHA-256).
2. **InnerOS Telemetría & Incident Ledger** (Conectada · Registro hash-verificable de eventos).
- *Demostración:* Sistema de ticketing NOC simulado.
- *Roadmap Futuro:* Conectores para Gmail, Notion, Drive, WhatsApp y GitHub.

### C. Permisos, Aislamiento y Human-in-the-Loop (HITL)
- Matriz RBAC (Admin, Tech Lead, L1 Support, Auditor).
- Separación lógica de tenants (conocimiento interno vs tenants de clientes).
- **HITL Obligatorio:** Ninguna remediación activa se ejecuta sin aprobación expresa de un operador humano.
- Fuentes maestras en solo lectura para evitar contaminación de runbooks.

### D. El Equipo Oficial de Agentes Mycelium
- **Cordy (Tecnología & Diagnóstico):** Especialista en redes, conmutación Cisco/MikroTik y citación textual con hash SHA-256 (Caso A).
- **Bolete (Operaciones & Continuidad):** Especialista en guardia NOC, seguimiento de tickets y relevos sellados (Caso C).
- **Shiitake (Personas & Capacitación):** Tutor técnico de nuevos ingenieros con rutas formativas y exámenes contextuales (Caso B).
- **Amanita (Gobernanza & Políticas):** Guardián conceptual de SLAs, límites de autorización y auditoría.

### E. Primer Día, Rutina Operativa y Primera Consulta Útil
- **Rutina Operativa Diaria:** 08:00 Relevo con Bolete ➔ 11:30 Diagnóstico con Cordy ➔ 15:00 Capacitación con Shiitake ➔ 17:00 Cierre y sellado SHA-256.
- **Tu Primera Semana:** Cronograma visual del valor acumulado de Día 1 a Día 5.
- **Primera Consulta en Vivo con Cordy:** Falla de puerto err-disabled por BPDU Guard en switch Cisco Catalyst. Cordy resuelve en 8.63s citando textualmente el runbook verificado con sello SHA-256.
- **Ciclo Agéntico Completo:** Botón *"Guardar en Memoria Reutilizable"*, cerrando el ciclo:
  $$\text{Observar} \longrightarrow \text{Recordar} \longrightarrow \text{Razonar} \longrightarrow \text{Validar} \longrightarrow \text{Aprender} \longrightarrow \text{Reutilizar}$$
- **Exportación Markdown:** Descarga en 1 clic de `mycelium_onboarding_resumen.md`.
- **Evolución Futura:** Conversión de procedimientos recurrentes en *Skills Empresariales* ejecutables.

---

## 4. Los Tres Casos de Uso Oficiales

### Caso A — Cordy: Diagnóstico Técnico Inteligente
Recupera fragmentos canónicos de SOPs ante fallas de conmutación STP, VLANs o DHCP. Entrega causa raíz, acción correctiva, comando de verificación y cita textual con hash SHA-256.

### Caso B — Shiitake: Capacitación de Nuevos Técnicos
Currículo guiado por roles y evaluador interactivo que califica respuestas de postulantes contra los SOPs corporativos, otorgando puntaje, feedback y dictamen (`APROBADO` / `REINTENTAR`).

### Caso C — Bolete: Continuidad y Relevos NOC
Agrega eventos de guardia, redacta el informe de relevo estructurado y lo sella en el **Audit Ledger SHA-256**, garantizando trazabilidad y detección de alteraciones.

---

## 5. Producción Audiovisual Corporativa

Se distinguen dos activos audiovisuales para la candidatura:
1. **Video Master Automatizado (Primario Oficial):**
   - Archivo: [`docs/enterprise_second_brain_pitch_1080p.mp4`](docs/enterprise_second_brain_pitch_1080p.mp4)
   - Formato: 1920x1080 Full HD a 25fps, 1:51 minutos (111.28s).
   - Locución: Síntesis neural en español de alta fidelidad (Piper TTS `es_ES-sharvard-medium`).
   - Subtítulos: Integrados con caja translúcida y tipografía centrada ([`docs/subtitles.srt`](docs/subtitles.srt)).
   - Ejecución: Automatización end-to-end con Playwright capturando el frontend y backend reales en AMD ROCm.
2. **Video de Pitch en YouTube (Candidatura Oficial):**
   - Enlace oficial: `[Enlace Unlisted YouTube Oficial - A incorporar por Rafael]`.
   - Archivo de respaldo: `docs/enterprise_second_brain_pitch_1080p.mp4` disponible directamente en el repositorio.

---

## 6. Auditoría de Aceptación (12/12 PASS) & Evidencias

La candidatura ha superado la suite completa de 12 pruebas de aceptación automatizadas sobre la instancia pública [https://second-brain.pcdoctor.ai](https://second-brain.pcdoctor.ai):

| Prueba | Criterio de Auditoría | Resultado | Evidencia |
| :---: | :--- | :---: | :--- |
| **TEST_01** | Acceso público sin autenticación (HTTP 200) | **PASS (1.89s)** | [Captura Landing](docs/screenshots/audit-01-landing-verified.png) |
| **TEST_02** | Landing cinematográfica & canvas 60fps | **PASS** | [Captura Canvas](docs/screenshots/mycelium-cinematic-landing.png) |
| **TEST_03** | Wizard de onboarding en 5 pasos navegable | **PASS** | [Captura Onboarding](docs/screenshots/second-brain-onboarding-verified.png) |
| **TEST_04** | Guardado de perfil & 2 fuentes recomendadas | **PASS** | [Captura Fuentes](docs/screenshots/audit-02-step-b-sources.png) |
| **TEST_05** | Consulta en vivo Cordy (Qwen 30B + citas + hash) | **PASS (8.63s)** | [Captura Cordy](docs/screenshots/audit-03-cordy-live-query.png) |
| **TEST_06** | Promoción a memoria reutilizable Cognee | **PASS** | [Captura Sesión Memoria](docs/screenshots/audit-03-cordy-live-query.png) |
| **TEST_07** | Evaluación técnica Shiitake (Score 90%) | **PASS (5.36s)** | [Captura Shiitake](docs/screenshots/audit-04-shiitake-evaluation.png) |
| **TEST_08** | Relevo NOC Bolete con sello SHA-256 | **PASS (8.16s)** | [Captura Bolete](docs/screenshots/audit-05-bolete-handoff.png) |
| **TEST_09** | Exportación Markdown (`.md` descargable) | **PASS (3007 B)** | [Archivo Descargado](docs/FINAL_RELEASE_ACCEPTANCE.md#test-09) |
| **TEST_10** | Reinicio seguro del recorrido a Paso 0 | **PASS** | [Captura Reset](docs/screenshots/audit-06-reset-verified.png) |
| **TEST_11** | Diseño responsive verificado (iPhone 14) | **PASS** | [Captura Móvil](docs/screenshots/audit-07-mobile-verified.png) |
| **TEST_12** | Cero errores JS, HTTP 500 y fuga de datos privados | **PASS** | [Reporte de Seguridad](docs/FINAL_RELEASE_ACCEPTANCE.md#test-12) |

---

## 7. Ejecución y Pruebas Técnicas

```bash
# Servidor backend con loopback local Qwen 30B vLLM
python3 -m uvicorn api.server:app --host 0.0.0.0 --port 8156

# Suite de pruebas unitarias (8/8 PASS)
python3 tests/run_tests.py

# Prueba de integración cruzada (1/1 PASS)
pytest tests/test_inneros_cross_event.py
```
