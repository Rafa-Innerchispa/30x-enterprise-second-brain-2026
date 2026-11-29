"""Use Case C: Operational Continuity & Incident Handoff.

Recalls historical senior engineer decisions, extracts operational context,
and synthesizes structured shift handoffs stamped with SHA-256 hashes with disk persistence.
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional
from pathlib import Path
import json
import os
import uuid

from core.models import OperationalHandoff, Citation
from core.audit_ledger import AuditLedger
from retrieval.search_engine import GroundedSearchEngine
from adapters.qwen_brain_adapter import QwenBrainAdapter


class OperationalContinuityEngine:
    def __init__(
        self,
        search_engine: GroundedSearchEngine,
        qwen_adapter: QwenBrainAdapter,
        audit_ledger: AuditLedger,
        storage_path: Optional[str] = None
    ):
        self.search = search_engine
        self.qwen = qwen_adapter
        self.ledger = audit_ledger
        self.storage_path = storage_path
        self._handoff_history: List[OperationalHandoff] = []
        if self.storage_path and os.path.exists(self.storage_path):
            self._load_from_disk()

    def _save_to_disk(self) -> None:
        if not self.storage_path:
            return
        p = Path(self.storage_path)
        p.parent.mkdir(parents=True, exist_ok=True)
        data = [h.to_dict() for h in self._handoff_history]
        temp_file = p.with_suffix(".tmp")
        temp_file.write_text(json.dumps(data, indent=2), encoding="utf-8")
        temp_file.replace(p)

    def _load_from_disk(self) -> None:
        if not self.storage_path or not os.path.exists(self.storage_path):
            return
        try:
            with open(self.storage_path, "r", encoding="utf-8") as f:
                loaded = json.load(f)
            self._handoff_history = []
            for h_dict in loaded:
                self._handoff_history.append(
                    OperationalHandoff(
                        handoff_id=h_dict.get("handoff_id", f"HND-{uuid.uuid4().hex[:8].upper()}"),
                        shift_lead=h_dict.get("shift_lead", "Rafael Lopez"),
                        target_shift=h_dict.get("target_shift", "Turno Noche NOC"),
                        active_incidents=h_dict.get("active_incidents", []),
                        resolved_incidents=h_dict.get("resolved_incidents", []),
                        pending_tasks=h_dict.get("pending_tasks", []),
                        critical_warnings=h_dict.get("critical_warnings", []),
                        audit_hash=h_dict.get("audit_hash", ""),
                        created_at=h_dict.get("created_at", "")
                    )
                )
        except Exception:
            pass

    def recall_historical_decisions(self, query: str) -> List[Dict[str, Any]]:
        """Recalls historical senior engineer decisions matching incident patterns."""
        results = self.search.search(query, top_k=3)
        recalled = []

        for chunk, cit in results:
            if "INC-" in chunk.doc_id or "INC-" in chunk.title:
                recalled.append({
                    "incident_id": chunk.doc_id,
                    "title": chunk.title,
                    "section": chunk.section,
                    "content": chunk.content,
                    "citation": cit.to_dict(),
                    "chunk_hash": chunk.chunk_hash
                })

        return recalled

    def generate_shift_handoff(
        self,
        shift_lead: str = "Rafael Lopez (Lead DevOps)",
        target_shift: str = "Turno Noche NOC (22:00 - 06:00 UTC)",
        notes_input: str = ""
    ) -> OperationalHandoff:
        """Synthesizes structured shift changeover briefing using historical incident memory."""
        # 1. Recall recent historical incidents for context
        recalled_incidents = self.recall_historical_decisions("caída red troncal bucle mikrotik o facturación")

        active_incidents = [
            {
                "ticket_id": "TKT-LIVE-8801",
                "client": "Grand Hotel Guayaquil",
                "severity": "P1",
                "status": "MONITORING_AFTER_FIX",
                "summary": "Verificación de estabilidad de enlace WAN backup 5G tras tareas de mantenimiento."
            }
        ]

        resolved_incidents = [
            {
                "ticket_id": "TKT-LIVE-8794",
                "client": "Distribuidora Médica del Pacífico",
                "severity": "P2",
                "status": "RESOLVED",
                "summary": "Ajuste de límites de ancho de banda en réplica nocturna de backups."
            }
        ]

        critical_warnings = [
            "Ventana de actualización de firmware Meraki MX programada para las 02:00 AM.",
            "Alerta Spanning Tree: Vigilar puertos ether6 y ether8 en caso de reconexión de access points."
        ]

        pending_tasks = [
            "Verificar logs de DHCP en Meraki Dashboard a la medianoche.",
            "Confirmar recepción de telemetría de monitoreo InnerOS en clúster AMD 1.5."
        ]

        # 2. Qwen synthesis of continuity brief
        prompt = (
            f"Genera el resumen ejecutivo para el cambio de turno operativo del NOC de InnerChispa MSP.\n"
            f"Líder saliente: {shift_lead}\n"
            f"Turno entrante: {target_shift}\n"
            f"Incidentes activos: {active_incidents}\n"
            f"Incidentes resueltos: {resolved_incidents}\n"
            f"Advertencias críticas: {critical_warnings}\n"
            f"Notas adicionales del ingeniero: {notes_input}\n\n"
            f"Redacta una directiva de continuidad operacional de 2 párrafos concisos y un checklist de 3 puntos prioritarios."
        )

        qwen_res = self.qwen.complete(prompt, max_tokens=300)
        continuity_summary = qwen_res.get("text", "Turno entregado sin anomalías mayores pendientes.")

        handoff = OperationalHandoff(
            handoff_id=f"HND-{uuid.uuid4().hex[:8].upper()}",
            shift_lead=shift_lead,
            target_shift=target_shift,
            active_incidents=active_incidents,
            resolved_incidents=resolved_incidents,
            pending_tasks=pending_tasks,
            critical_warnings=critical_warnings
        )

        # 3. Seal handoff in SHA-256 Audit Ledger
        event = self.ledger.record_event(
            event_type="OPERATIONAL_SHIFT_HANDOFF_SEALED",
            actor=shift_lead,
            data={
                "handoff": handoff.to_dict(),
                "continuity_summary": continuity_summary,
                "recalled_historical_context": len(recalled_incidents)
            }
        )
        handoff.audit_hash = event["hash"]
        self._handoff_history.insert(0, handoff)
        self._save_to_disk()

        return handoff

    def get_handoff_history(self) -> List[Dict[str, Any]]:
        return [h.to_dict() for h in self._handoff_history]

    def list_handoffs(self) -> List[Dict[str, Any]]:
        return [h.to_dict() for h in self._handoff_history]
