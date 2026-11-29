# Enterprise Second Brain — Mycelium Challenge
## Tu empresa sabe mucho. Ahora puede recordarlo.

> **Hackathon 30X Makers** — Reto Oficial: **MYCELIUM** (*Onboarding para un Área Empresarial y Tres Casos de Uso de Alto Valor*)  
> **Candidatura Oficial Única:** InnerChispa AI Labs (`Rafa-Innerchispa`)  
> **Vertical Seleccionada:** **OPERACIONES** (*IT Managed Service Providers, NOC & Soporte Tecnológico — Caso Inspirado en PC Doctor*)  
> **Persona Protagonista:** Nuevo **Responsable de Operaciones / Supervisor NOC** en su primer día.  
> **Demostración Pública:** [https://second-brain.pcdoctor.ai](https://second-brain.pcdoctor.ai)  
> **Host Soberano:** AMD 1.5 ROCm (`ralfiia-amd` — Radeon AI PRO R9700 32GB / Qwen3-Coder-30B local vLLM)  
> **Video Corporativo 1080p:** [`docs/enterprise_second_brain_pitch_1080p.mp4`](docs/enterprise_second_brain_pitch_1080p.mp4) (Locución en español + subtítulos sincronizados)  
> **Integridad Técnica:** *Prototipo independiente conforme al brief del hackathon; mitigación activa de alucinaciones con citación textual y sellos SHA-256.*

---

## 1. Landing Cinematográfica (Estilo CreatorCore)

Inspirada en los patrones visuales y la tipografía editorial de [CreatorCore](https://creatorcore.ai), la plataforma incorpora una entrada de alto impacto para jurados y evaluadores:
- **Titular Editorial:**  
  *Tu empresa sabe mucho. Ahora puede recordarlo.*
- **Topología Interactiva en Vivo (Canvas 60fps):** Visualización de la malla neural de Mycelium conectando runbooks, telemetría, el núcleo de inferencia, los 4 agentes y el ledger inmutable.
- **Presentación Visual de los Agentes:** Tarjetas dedicadas para **Cordy**, **Bolete** y **Shiitake** con accesos directos de 1 clic a sus casos de uso.
- **Acceso Inmediato:** Botón principal *"Comienza con tu segundo cerebro"* y botón secundario *"Explorar demostración"*.

---

## 2. Experiencia del Jurado: Recorrido Guiado en 7 Etapas

El sistema guía al evaluador en una secuencia fluida:
```
1. Landing ➔ 2. Entrevista ➔ 3. Fuentes ➔ 4. Permisos ➔ 5. Agentes ➔ 6. Primer Día ➔ 7. Consulta Útil & Memoria
```

### A. Bienvenida y Entrevista de Rol
Calibra la empresa (*PC Doctor / MSP Tech Services*), departamento (*Operaciones / NOC*), cargo (*Responsable de Operaciones*), responsabilidades críticas y el objetivo de reducir el MTTR en un 40%.

### B. Mapa de Conocimiento (2 Fuentes Clave Recomendadas)
Siguiendo la guía oficial de [Primeros Pasos Mycelium](https://mycelium-ai.co/es/primeros-pasos), se conectan dos fuentes maestras:
1. **SOPs Técnicos Cisco & MikroTik** (Conectada · Solo lectura verificada · Hashes SHA-256).
2. **InnerOS Telemetría & Incident Ledger** (Conectada · Auditoría inmutable de eventos).
- *Demostración:* Sistema de ticketing NOC simulado.
- *Roadmap Futuro:* Conectores para Gmail, Notion, Drive, WhatsApp y GitHub.

### C. Permisos, Aislamiento y Human-in-the-Loop (HITL)
- Matriz RBAC (Admin, Tech Lead, L1 Support, Auditor).
- Aislamiento estricto multinquilino (conocimiento interno vs tenants de clientes).
- **HITL Obligatorio:** Ninguna remediación activa se ejecuta sin aprobación expresa de un operador humano.
- Fuentes maestras en solo lectura para evitar contaminación de runbooks.

### D. El Equipo Oficial de Agentes Mycelium
- **Cordy (Tecnología & Diagnóstico):** Especialista en redes, conmutación Cisco/MikroTik y citación textual con hash SHA-256 (Caso A).
- **Bolete (Operaciones & Continuidad):** Especialista en guardia NOC, seguimiento de tickets y relevos sellados (Caso C).
- **Shiitake (Personas & Capacitación):** Tutor técnico de nuevos ingenieros con rutas formativas y exámenes contextuales (Caso B).
- **Amanita (Gobernanza & Políticas):** Guardián conceptual de SLAs, límites de autorización y auditoría.

### E. Primer Día, Rutina Operativa y Primera Consulta Útil
- **Rutina Operativa Diaria:** 08:00 Relevo con Bolete ➔ 11:30 Diagnóstico con Cordy ➔ 15:00 Capacitación con Shiitake ➔ 17:00 Cierre y firma criptográfica.
- **Tu Primera Semana:** Cronograma visual del valor acumulado de Día 1 a Día 5.
- **Primera Consulta en Vivo con Cordy:** Falla de puerto err-disabled por BPDU Guard en switch Cisco Catalyst. Cordy resuelve en 1.5 segundos citando textualmente el runbook verificado con sello SHA-256.
- **Ciclo Agéntico Completo:** Botón *"Guardar en Memoria Reutilizable"*, cerrando el ciclo:
  $$\text{Observar} \longrightarrow \text{Recordar} \longrightarrow \text{Razonar} \longrightarrow \text{Validar} \longrightarrow \text{Aprender} \longrightarrow \text{Reutilizar}$$
- **Exportación Markdown:** Descarga en 1 clic de `mycelium_onboarding_resumen.md`.
- **Evolución Futura:** Conversión de procedimientos recurrentes en *Skills Empresariales* ejecutables.

---

## 3. Los Tres Casos de Uso Oficiales

### Caso A — Cordy: Diagnóstico Técnico Inteligente
Recupera fragmentos canónicos de SOPs ante fallas de conmutación STP, VLANs o DHCP. Entrega causa raíz, acción correctiva, comando de verificación y cita textual con hash SHA-256.

### Caso B — Shiitake: Capacitación de Nuevos Técnicos
Currículo guiado por roles y evaluador interactivo que califica respuestas de postulantes contra los SOPs corporativos, otorgando puntaje, feedback y dictamen (`APROBADO` / `REINTENTAR`).

### Caso C — Bolete: Continuidad y Relevos NOC
Agrega eventos de guardia, redacta el informe de relevo estructurado y lo sella en el **Audit Ledger SHA-256**, garantizando trazabilidad total e inmutabilidad verificable.

---

## 4. Producción Audiovisual Corporativa

Se incluye la producción automatizada del video de pitch oficial:
- **Video Master:** [`docs/enterprise_second_brain_pitch_1080p.mp4`](docs/enterprise_second_brain_pitch_1080p.mp4)
- **Formato:** 1920x1080 Full HD a 60fps, 1:51 minutos de duración.
- **Locución:** Síntesis neural en español de alta calidad (Piper TTS modelo `es_ES-sharvard-medium`).
- **Subtítulos:** Sincronizados y formateados con estética CreatorCore ([`docs/subtitles.srt`](docs/subtitles.srt)).
- **Interacción Real:** Grabación en vivo mediante Playwright sobre el frontend y backend reales en AMD 1.5.

---

## 5. Galería de Capturas Verificadas

| Escena / Flujo | Captura Verificada |
| :--- | :--- |
| **Landing Cinematográfica** | [`docs/screenshots/mycelium-cinematic-landing.png`](docs/screenshots/mycelium-cinematic-landing.png) |
| **Paso A: Entrevista de Rol** | [`docs/screenshots/mycelium-step-a-interview.png`](docs/screenshots/mycelium-step-a-interview.png) |
| **Paso B: Mapa de 2 Fuentes** | [`docs/screenshots/mycelium-step-b-sources.png`](docs/screenshots/mycelium-step-b-sources.png) |
| **Paso C: Permisos & HITL** | [`docs/screenshots/mycelium-step-c-governance.png`](docs/screenshots/mycelium-step-c-governance.png) |
| **Paso D: Equipo de Agentes** | [`docs/screenshots/mycelium-step-d-agents.png`](docs/screenshots/mycelium-step-d-agents.png) |
| **Paso E: Primer Día & Cordy** | [`docs/screenshots/second-brain-onboarding-verified.png`](docs/screenshots/second-brain-onboarding-verified.png) |
| **Caso A: Diagnóstico (Cordy)** | [`docs/screenshots/mycelium-case-a-cordy.png`](docs/screenshots/mycelium-case-a-cordy.png) |
| **Caso B: Training (Shiitake)** | [`docs/screenshots/mycelium-case-b-shiitake.png`](docs/screenshots/mycelium-case-b-shiitake.png) |
| **Caso C: Handoff (Bolete)** | [`docs/screenshots/mycelium-case-c-bolete.png`](docs/screenshots/mycelium-case-c-bolete.png) |
| **Dashboard Escritorio** | [`docs/screenshots/second-brain-desktop-verified.png`](docs/screenshots/second-brain-desktop-verified.png) |
| **Dashboard Móvil** | [`docs/screenshots/second-brain-mobile-verified.png`](docs/screenshots/second-brain-mobile-verified.png) |

---

## 6. Ejecución y Pruebas

```bash
# Servidor backend con loopback local Qwen 30B vLLM
python3 -m uvicorn api.server:app --host 0.0.0.0 --port 8156

# Ejecutar suite de pruebas unitarias
python3 tests/run_tests.py

# Ejecutar prueba de integración cruzada
pytest tests/test_inneros_cross_event.py
```
