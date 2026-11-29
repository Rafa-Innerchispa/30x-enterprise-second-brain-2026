# Mini Challenge: Landing Funcional con Identidad Visual y Logo

> **Proyecto:** Enterprise Second Brain  
> **Participante:** InnerChispa AI Labs (`Rafa-Innerchispa`)  
> **Vertical:** Segundo Cerebro para Empresas & Gestión del Conocimiento  
> **Estado de Verificación:** VERIFICADO EN VIVO (AMD 1.5, Puerto 8156)  
> **Puntos Potenciales Estimados:** 150 pts  

---

## 1. Identidad de Marca y Rationale

**Nombre:** Enterprise Second Brain  
**Tagline:** *Cerebro Operacional Activo para MSPs: Citaciones Textuales Exactas, Cero Alucinaciones y Memoria Continua.*  
**Propuesta de Valor:** Transformar la base de conocimiento y los manuales de procedimientos (SOPs) de empresas de IT en un sistema activo y contextual de soporte que proporciona diagnósticos de red precisos citando hashes SHA-256 canónicos, capacita nuevos técnicos con evaluación automática y redacta relevos de guardia auditables.

---

## 2. Sistema de Diseño y Paleta Cromática

El frontend fue diseñado con una estética técnica de ingeniería de software (inspirada en Linear, Notion y Vercel), estructurada en torno a un tema Dark Mode de máxima claridad de datos:

| Elemento | Color HEX | Significado / Uso |
|---|---|---|
| **Fondo Principal** | `#0B0B16` | Deep Space — base oscura con matiz azul noche para contraste de código |
| **Superficie de Tarjetas** | `#121226` | Midnight Navy — contenedores de contenido y terminales |
| **Bordes y Separadores** | `#22223D` | Bordes discretos de alta precisión |
| **Acento Primario (Synapse)** | `#8B5CF6` | Púrpura eléctrico — conexiones del grafo, conocimiento activo y nodos |
| **Acento Secundario** | `#6366F1` | Índigo — consultas conversacionales y chunks verificados |
| **Verificación Exitosa** | `#10B981` | Esmeralda — citas verificadas con SHA-256 idéntico y quizzes aprobados |
| **Alerta / Citas** | `#F59E0B` | Ámbar — advertencia de información insuficiente |
| **Tipografía de Datos** | `JetBrains Mono` / `Inter` | Monospace para comandos, hashes e IPs; Sans-serif para documentación |

---

## 3. Logo e Iconografía Vectorial

El logotipo representa la sinapsis neuronal de conocimiento interconectada con la topología de red del MSP:

```svg
<svg width="40" height="40" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="40" height="40" rx="10" fill="#121226" stroke="#22223D" stroke-width="1.5"/>
  <circle cx="20" cy="14" r="3.5" fill="#8B5CF6"/>
  <circle cx="12" cy="26" r="3.5" fill="#6366F1"/>
  <circle cx="28" cy="26" r="3.5" fill="#10B981"/>
  <path d="M20 17.5V22.5M17 24.5L14.5 23M23 24.5L25.5 23" stroke="#8B5CF6" stroke-width="1.5" stroke-dasharray="2 2"/>
  <circle cx="20" cy="23" r="1.5" fill="#FFFFFF"/>
</svg>
```

---

## 4. URL Funcional y Estructura de la Landing

- **URL de Producción Local:** `http://192.168.1.5:8156/`
- **Secciones de Navegación Operativa (9 Secciones):**
  1. *Executive Overview:* Métricas de corpus, precisión de citas (100%), telemetría de inferencia local.
  2. *Ask Your Brain:* Chat RAG fundamentado con citas textuales y hash de fragmento.
  3. *Knowledge Base:* Visualizador jerárquico de SOPs (Cisco, MikroTik, AWS VPC).
  4. *Knowledge Graph:* Grafo interactivo en SVG con interconexión de conceptos e incidentes.
  5. *Technical Diagnostics (Caso A):* Módulo forense de incidentes de clientes con mitigación en 4 pasos.
  6. *Employee Onboarding (Caso B):* Academia técnica con cuestionario evaluado por Qwen 30B.
  7. *Operational Handoff (Caso C):* Bitácora de relevo de turnos con firma criptográfica.
  8. *Memory (Cognee Pipeline):* Adaptador de memoria semántica y aprendizaje continuo.
  9. *Integrations & InnerOS:* Conexión al bus de eventos y manifiesto de capacidades.

---

## 5. Verificación de Ejecución

- Servidor web: FastAPI + HTML5/CSS3 nativo.
- Comprobación: `curl -I http://192.168.1.5:8156/` devuelve `HTTP/1.1 200 OK` con `content-type: text/html; charset=utf-8`.
