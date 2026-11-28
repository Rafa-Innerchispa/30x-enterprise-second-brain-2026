# InnerChispa MSP — Matriz de Incidentes, SLAs y Cadena de Escalado
**Documento ID:** SOP-OPS-003  
**Revisión:** 3.1 (2026)  
**Autor:** Dirección de Operaciones & NOC InnerChispa

## 1. Clasificación de Severidad y Tiempos de Respuesta (SLAs)

| Nivel | Definición | Tiempo de Respuesta Inicial | Tiempo Máximo de Contención | Canales de Notificación |
|---|---|---|---|---|
| **P0 (Crítico)** | Caída total de infraestructura de cliente, centro de datos, enlace troncal o ataque activo de ransomware. | < 15 minutos | < 2 horas | Llamada telefónica directa, SMS de emergencia, Telegram NOC, alerta sonora. |
| **P1 (Alto)** | Falla parcial que degrada más del 30% de la capacidad operativa o indisponibilidad de servidor de base de datos primario. | < 30 minutos | < 4 horas | Telegram NOC, Ticket de alta prioridad en Mission Control. |
| **P2 (Medio)** | Afectación no crítica a un usuario o servicio con ruta alternativa disponible. | < 2 horas | < 1 día hábil | Portal de soporte y correo electrónico. |
| **P3 (Bajo)** | Solicitudes de cambio planificadas, consultas técnicas o aprovisionamiento menor. | < 8 horas | Según ventana de mantenimiento | Portal de soporte. |

## 2. Protocolo de Escalado para Incidentes P0
1. Minuto 0-15: Técnico de Guardia Nivel 1 realiza triage inicial, confirma impacto y ejecuta checklist de contingencia.
2. Minuto 16: Si la causa raíz no está aislada, escalar inmediatamente al Ingeniero Senior Nivel 3 y Lead de Arquitectura.
3. Minuto 30: Si persiste la indisponibilidad de clientes premium, notificar al Propietario (Rafael Lopez) y activar protocolo de comunicación ejecutiva con el cliente.
4. Minuto 60: Post-Incidente obligatorio: redacción de análisis de causa raíz (RCA) dentro de las 24 horas posteriores a la restauración.
