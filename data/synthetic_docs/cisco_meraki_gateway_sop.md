# Cisco Meraki MX Security Gateway — Procedimiento Operativo Estándar (SOP)
**Documento ID:** SOP-NET-001  
**Revisión:** 2.4 (2026)  
**Autor:** Departamento de Infraestructura de Redes InnerChispa MSP  
**Clasificación:** Confidencial / Operaciones Internas

## 1. Detección y Mitigación de Agotamiento de Pool DHCP

### Síntomas
- Estaciones de trabajo y terminales de punto de venta (POS) no reciben dirección IPv4 (IP `169.254.x.x`).
- Alertas en Meraki Dashboard: `DHCP pool exhausted on VLAN 10 (Office LAN)`.
- Alta tasa de paquetes `DHCP Discover` sin respuesta `DHCP Offer`.

### Procedimiento de Resolución Inmediata
1. Acceder al Meraki Dashboard: `Security & SD-WAN > Configure > Addressing & VLANs`.
2. Identificar la subred afectada (ejemplo: VLAN 10 `192.168.10.0/24`, rango DHCP actual `.100` a `.200` = 101 leases).
3. Reducir el tiempo de concesión (Lease Time):
   - Cambiar de `1 day` a `4 hours` para redes con alta rotación de invitados y dispositivos móviles.
4. Si la ocupación real supera el 90% de capacidad física:
   - Expandir la máscara de subred de `/24` a `/23` (`192.168.10.0/23`), liberando hasta 510 direcciones utilizables.
   - Guardar cambios y reiniciar switches de distribución para propagar nuevo scope.

---

## 2. Conmutación por Falla (Uplink Failover) y Enlace Celular 5G

### Comportamiento Esperado
- El MX monitorea periódicamente la conectividad WAN1 y WAN2 usando sondeos ICMP hacia `8.8.8.8` y `208.67.222.222`.
- Si la pérdida de paquetes en WAN1 supera el 40% durante más de 30 segundos, el tráfico de misión crítica se enruta por WAN2 o el módem celular integrado.

### Acciones de Recuperación
- Verificar estado físico del módem celular: LED verde fijo indica señal RSRP > -85 dBm.
- Si la WAN1 primaria regresa a estado operativo (pérdida < 5% durante 5 minutos continuos), el MX ejecutará failback automático sin interrupción perceptible de sesiones TCP.
