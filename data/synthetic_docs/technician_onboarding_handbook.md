# Manual de Onboarding para Técnicos de Soporte e Infraestructura MSP
**Documento ID:** HR-TECH-004  
**Revisión:** 2.0 (2026)  
**Autor:** Gestión de Talento y Operaciones Técnicas InnerChispa

## 1. Semana 1: Configuración de Acceso y Buenas Prácticas de Seguridad

### Checklist Inicial Obligatorio
- [ ] Activar autenticación multifactor (FIDO2 WebAuthn o TOTP con hardware key) en todas las plataformas corporativas.
- [ ] Clonar e inicializar el entorno de desarrollo local con llaves SSH firmadas (`ed25519`).
- [ ] Leer y firmar la política de No-Divulgación (NDA) y Directrices de Protección de Datos de Clientes.
- [ ] Configurar acceso al bastión SSH y al registro de auditoría de InnerOS.
- [ ] Prohibido terminantemente almacenar contraseñas en texto plano en tickets, chats o blocs de notas. Usar exclusivamente el Vault de Credenciales institucional.

## 2. Protocolo de Atención en Sitio al Cliente
- **Presentación:** Identificarse con uniforme corporativo y credencial digital emitida por InnerChispa.
- **Check-in:** Registrar la visita inmediatamente al llegar en el sistema de campo mediante el bot de Telegram o app móvil de servicio.
- **Autorización de Cambios:** NUNCA reiniciar o desconectar switches troncales sin ventana de mantenimiento aprobada y notificación previa al contacto técnico del cliente.
- **Check-out:** Antes de retirarse, solicitar la firma digital del responsable del sitio y adjuntar evidencia fotográfica del rack ordenado.
