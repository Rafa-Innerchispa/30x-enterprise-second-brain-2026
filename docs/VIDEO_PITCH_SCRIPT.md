# Guion de Video Pitch y Guía de Demostración (3 Minutos)
## Enterprise Second Brain — Reto Mycelium: Onboarding & Casos de Uso en Operaciones
**Hackathon 30X Makers | InnerChispa AI Labs**

---

### Ficha Técnica del Pitch
- **Duración Máxima:** 3:00 minutos (180 segundos exactos).
- **Vertical Seleccionada:** **OPERACIONES** (IT Managed Service Providers & Soporte Tecnológico — Caso Inspirado en PC Doctor).
- **Persona Protagonista:** Nuevo **Responsable de Operaciones / NOC Lead** que se incorpora a la compañía en su primer día.
- **Narrativa Central:** El recorrido del usuario desde su primer ingreso, la entrevista de rol, la selección recomendada de fuentes, la activación del equipo de agentes especializados, la primera consulta útil con citación exacta, y la resolución de incidentes con memoria reutilizable.
- **URL Demostración Pública:** `https://second-brain.pcdoctor.ai` (o `http://192.168.1.5:8156`).
- **Aviso de Integridad:** *Prototipo independiente construido para el reto oficial Mycelium AI en Hackathon 30X Makers.*

---

### Estructura Temporal Minuto a Minuto

```
[0:00 - 0:35] BLOQUE 1: El Desafío del Primer Día en Operaciones y Bienvenida a Mycelium
[0:35 - 1:15] BLOQUE 2: Entrevista Guiada y Conexión de las 2 Fuentes Clave
[1:15 - 1:45] BLOQUE 3: Activación del Equipo de Agentes (Cordy, Bolete, Shiitake, Amanita)
[1:45 - 2:20] BLOQUE 4: Primera Consulta Útil con Cordy y Demostración en Vivo
[2:20 - 2:45] BLOQUE 5: Continuidad y Capacitación (Casos B y C) + Ciclo de Reutilización
[2:45 - 3:00] BLOQUE 6: Cierre, Impacto en MTTR y Valor para Empresas de Soporte
```

---

### Guion Detallado con Cues Visuales

#### BLOQUE 1: El Desafío del Primer Día en Operaciones (0:00 – 0:35)
- **Visual:**
  - `[0:00 - 0:15]` Presentador a cámara o vista general con el titular: *Mycelium Enterprise: Onboarding para Operaciones de TI*.
  - `[0:15 - 0:35]` Navegador mostrando la landing de `second-brain.pcdoctor.ai`. El cursor hace clic en el botón superior **"Onboarding Mycelium (5 Pasos)"** para abrir el modal del recorrido inicial.
- **Locución (Presentador):**
  > "Cuando un nuevo Responsable de Operaciones entra a una empresa de soporte tecnológico como PC Doctor, se enfrenta a una avalancha caótica: cientos de tickets sin clasificar, wikis dispersas, runbooks desactualizados y el miedo constante de que una caída de red se extienda por horas porque nadie sabe dónde está la documentación correcta.
  > 
  > Hoy presentamos **Enterprise Second Brain**, un prototipo independiente diseñado para el reto **Mycelium**, que transforma por completo la incorporación de un líder de operaciones mediante un recorrido en 5 pasos y un equipo de 4 agentes especializados."

---

#### BLOQUE 2: Entrevista Guiada y Selección de Fuentes Iniciales (0:35 – 1:15)
- **Visual:**
  - `[0:35 - 0:55]` **Paso A (Entrevista):** Se muestran los campos pre-cargados para *PC Doctor / MSP Tech Services*, cargo *Responsable de Operaciones*, objetivo *Reducir MTTR en 40%* y los problemas frecuentes de silos entre guardias. El usuario hace clic en *Guardar Perfil*.
  - `[0:55 - 1:15]` **Paso B (Mapa de Fuentes):** La pantalla destaca las **dos fuentes iniciales recomendadas**:
    1. *SOPs Técnicos Cisco & MikroTik* (Conectada · Solo Lectura).
    2. *InnerOS Telemetría & Incident Ledger* (Conectada · Auditoría).
    Se señalan las fuentes de demostración (Ticketing sintético) y el roadmap futuro (Gmail, Notion, WhatsApp). Clic en *Continuar a Permisos*.
- **Locución:**
  > "Siguiendo la metodología oficial de Mycelium, el proceso arranca con una entrevista guiada. El sistema no hace preguntas genéricas: calibra el departamento, los SLAs comprometidos y los dolores reales del turno NOC.
  > 
  > Inmediatamente, la guía de *Primeros Pasos* recomienda no saturar el cerebro: conectamos **dos fuentes de conocimiento clave**: los procedimientos de conmutación de red y la telemetría del sistema. Las fuentes operativas quedan protegidas en solo lectura, con un esquema estricto de gobernanza humana (Human-in-the-Loop) donde ninguna acción de remediación se ejecuta sin supervisión."

---

#### BLOQUE 3: El Equipo de Agentes Mycelium (1:15 – 1:45)
- **Visual:**
  - `[1:15 - 1:45]` **Paso D:** Se despliega la cuadrícula con los cuatro agentes:
    - **Cordy** (Tecnología y Diagnóstico) en verde esmeralda.
    - **Bolete** (Operaciones y Continuidad) en cian.
    - **Shiitake** (Personas y Capacitación) en ámbar.
    - **Amanita** (Gobernanza y Políticas) en púrpura.
- **Locución:**
  > "Mycelium no ofrece un asistente genérico, sino un equipo complementario:
  > **Cordy**, especialista en diagnóstico de infraestructura y redes;
  > **Bolete**, centrado en la continuidad operativa y el relevo de turnos;
  > **Shiitake**, el tutor que capacita a nuevos técnicos con exámenes contextuales;
  > y **Amanita**, la salvaguarda de gobernanza que audita límites de autorización y aislamiento multinquilino."

---

#### BLOQUE 4: Primera Consulta Útil con Cordy (1:45 – 2:20)
- **Visual:**
  - `[1:45 - 2:05]` **Paso E (Primer Día):** En la sección de primera consulta, aparece la pregunta técnica:
    *«Switch Cisco Catalyst 2960 con puerto Gi0/1 en err-disabled por BPDU Guard tras conexión de switch no autorizado. ¿Cuál es el procedimiento?»*
  - `[2:05 - 2:20]` El usuario hace clic en **"Consultar a Cordy con Citas Reales"**. El sistema responde en vivo en 1.5 segundos:
    - Muestra la solución técnica estructurada.
    - Resalta la **citación textual exacta** del documento `cisco_stp_troubleshooting.md`.
    - Muestra el hash de trazabilidad SHA-256.
- **Locución:**
  > "En su primer día, el operador ya puede resolver un incidente crítico real. Al consultar una caída por BPDU Guard en un switch de cliente, **Cordy** no alucina ni inventa comandos: cita el párrafo exacto del runbook corporativo verificado, entrega los pasos ordenados de remediación física y aislamiento, y sella la respuesta con un identificador inmutable.
  > 
  > El nuevo responsable de operaciones acaba de resolver en noventa segundos una falla que antes requería escalar con ingenieros senior."

---

#### BLOQUE 5: Reutilización de Conocimiento y Casos B y C (2:20 – 2:45)
- **Visual:**
  - `[2:20 - 2:32]` El usuario presiona el botón **"Guardar en Memoria Reutilizable"**, activando el ciclo *Observar &rarr; Recordar &rarr; Razonar &rarr; Validar &rarr; Aprender &rarr; Reutilizar*.
  - `[2:32 - 2:45]` Clic en los accesos directos:
    - Rápido vistazo al **Caso B (Shiitake)**: Evaluación interactiva a un técnico junior sobre DHCP.
    - Rápido vistazo al **Caso C (Bolete)**: Relevo de turno NOC con resumen de alertas y hash criptográfico.
- **Locución:**
  > "Aquí ocurre la verdadera magia de Mycelium: con un solo clic, esta solución validada entra a la memoria compartida.
  > Cuando el turno nocturno inicie, **Bolete** ya sabrá que la interfaz fue aislada y lo incluirá en el relevo sellado.
  > Y cuando ingrese un nuevo técnico, **Shiitake** usará este mismo caso para evaluarlo. El conocimiento ya no vive en la cabeza de una persona: vive en el micelio empresarial."

---

#### BLOQUE 6: Cierre y Valor de Negocio (2:45 – 3:00)
- **Visual:**
  - `[2:45 - 3:00]` Cámara al presentador o pantalla final con la URL `second-brain.pcdoctor.ai`, el sello *Prototipo Independiente · 30X Makers* y los logotipos de Mycelium e InnerChispa.
- **Locución (Cierre):**
  > "Mycelium transforma el caos operativo en una ventaja competitiva: onboarding inmediato, cero pérdida de conocimiento entre turnos y resolución auditada de incidentes desde el día uno.
  > 
  > Esto es **Enterprise Second Brain**. Muchas gracias."

---

### Checklist de Grabación para el Pitch
1. [ ] Micrófono nítido, sin eco ambiental.
2. [ ] Navegador limpio en resolución 1920x1080 (zoom 100%).
3. [ ] Probar previamente la consulta con Cordy para verificar tiempo de respuesta (inferencia local en AMD 1.5).
4. [ ] Iniciar el video con el modal visible o abriéndolo directamente en el primer clic.
5. [ ] Mantener el temporizador visible para no superar los 180 segundos.
