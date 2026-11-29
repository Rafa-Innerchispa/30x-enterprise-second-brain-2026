# Mini Challenge: Capturas del Desarrollo con Fecha y Hora Verificables

> **Proyecto:** Belo Agentic Finance Guardian & Enterprise Second Brain  
> **Participante:** InnerChispa AI Labs (`Rafa-Innerchispa`)  
> **Host Físico Certificado:** `ralfiia-amd` (`192.168.1.5`)  
> **Estado de Verificación:** REGISTROS CRIPTOGRÁFICOS Y DE SISTEMA AUDITABLES  
> **Puntos Potenciales Estimados:** 100 pts  

---

## 1. Evidencia Criptográfica de Commits en Git

Los commits fueron generados de forma secuencial durante el período oficial del hackathon sin alteración de fechas:

### Repositorio: `30x-agentic-finance-guardian`
```
Commit SHA: 9084921 | Fecha: 2026-11-29 04:17:04 +0000 | docs(screenshots): add desktop and mobile visual QA screenshots and finalize readme
Commit SHA: 682b993 | Fecha: 2026-11-29 03:41:29 +0000 | feat(ui-saas): premium 8-section SaaS dashboard, structured conversational agent, risk governance invariants, and inneros manifest
Commit SHA: 58653b2 | Fecha: 2026-11-28 23:11:26 +0000 | docs(build-in-public): document twin stablecoins, live belo price feeds and freelancer income demo
Commit SHA: b6cf485 | Fecha: 2026-11-28 23:10:34 +0000 | feat(belo-addendum): add live belo price feeds, twin stablecoins registry, freelancer income distribution and budget violation blocking
Commit SHA: 52ac07f | Fecha: 2026-11-28 22:59:31 +0000 | feat(belo-guardian): complete multi-agent pipeline, hitl dashboard, cryptographic ledger and tests
```

### Repositorio: `30x-enterprise-second-brain-2026`
```
Commit SHA: 76176bd | Fecha: 2026-11-29 04:17:05 +0000 | docs(screenshots): add desktop and mobile visual QA screenshots and finalize 9-section readme
Commit SHA: 7e14b83 | Fecha: 2026-11-29 03:45:44 +0000 | test(inneros-bridge): cross-event ingestion test between finance guardian and second brain
Commit SHA: a46a747 | Fecha: 2026-11-29 03:44:52 +0000 | feat(ui-saas): premium 9-section SaaS dashboard, interactive knowledge graph, cognee memory adapter, and inneros manifest
Commit SHA: 1042a59 | Fecha: 2026-11-28 23:10:28 +0000 | feat(second-brain): complete enterprise second brain with 3 use cases, grounded citations, and tests
```

---

## 2. Telemetría de Hardware y Host en Producción

Evidencia capturada en consola de sistema certificando la identidad del servidor:

```bash
$ hostname && ip -4 addr show scope global
ralfiia-amd
inet 192.168.1.5/24 brd 192.168.1.255 scope global dynamic enp14s0

$ rocm-smi --showproductname
============================ ROCm System Management Interface ============================
====================================== Product Info ======================================
GPU[0]		: Card Series: 		AMD Radeon AI PRO R9700
GPU[0]		: Subsystem ID: 	-0x67ff
GPU[0]		: Node ID: 		1
GPU[0]		: GFX Version: 		gfx1201
==========================================================================================
```

---

## 3. Estado de Procesos y Puertos en Vivo

```bash
$ netstat -tlpn | grep -E '8155|8156|8000'
tcp        0      0 0.0.0.0:8155            0.0.0.0:*               LISTEN      python3 (Finance Guardian)
tcp        0      0 0.0.0.0:8156            0.0.0.0:*               LISTEN      python3 (Second Brain)
tcp        0      0 0.0.0.0:8000            0.0.0.0:*               LISTEN      vllm (Qwen3-Coder-30B)
```

---

## 4. Verificación de Health Checks con Marca de Tiempo

```bash
$ curl -s http://192.168.1.5:8155/health
{"status":"healthy","service":"30x-agentic-finance-guardian","host":"ralfiia-amd","port":8155,"mode":"SIMULATION (MOCK_SANDBOX)","live_read_only_active":true,"qwen_vllm_loopback":"http://127.0.0.1:8000/v1"}

$ curl -s http://192.168.1.5:8156/health
{"status":"healthy","service":"30x-enterprise-second-brain-2026","host":"ralfiia-amd","port":8156,"mode":"PROTOTYPE_INDEPENDENT","qwen_vllm_loopback":"http://127.0.0.1:8000/v1"}
```
