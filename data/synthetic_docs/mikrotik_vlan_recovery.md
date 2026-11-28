# MikroTik RouterOS v7 — Guía de Recuperación y Prevención de Bucles VLAN
**Documento ID:** SOP-NET-002  
**Revisión:** 1.8 (2026)  
**Autor:** Especialistas de Core Switching InnerChispa MSP

## 1. Detección de Bucle de Capa 2 (Broadcast Storm)

### Síntomas
- CPU del router al 100% de utilización constante en el proceso `networking` o `bridge`.
- Caída masiva de conectividad en múltiples switches downstream.
- Los contadores de tráfico RX en interfaces `ether2` a `ether8` crecen exponencialmente a tasas superiores a 150,000 pps sin tráfico legítimo aparente.

### Procedimiento de Aislamiento
1. Conectar consola serial o WinBox mediante MAC Winbox directo (puerto de servicio aislado `ether1`).
2. Ejecutar `/interface bridge set [find] protocol-mode=mstp` o habilitar Rapid Spanning Tree Protocol (`rstp`).
3. Comprobar puertos bloqueados automáticamente: `/interface bridge port print where role=alternate`.
4. Si un switch no administrado causó el bucle:
   - Habilitar `/interface bridge filter add chain=forward mac-protocol=ip action=drop` temporalmente para calmar la tormenta.
   - Desactivar puertos uno a uno hasta que el uso de CPU descienda a valores normales (<15%).

---

## 2. Configuración Segura de VLAN Filtering en Bridge Hardware Offload

Para plataformas con chip switch Marvell o Qualcomm:
- NUNCA configurar múltiples bridges de software. Utilizar un único puente (`bridge1`) con `vlan-filtering=yes`.
- Especificar `/interface bridge vlan add bridge=bridge1 tagged=ether1,sfp-sfpplus1 untagged=ether2,ether3 vlan-ids=20,30`.
- Asegurar `frame-types=admit-only-vlan-tagged` en puertos troncales hacia switches de acceso.
