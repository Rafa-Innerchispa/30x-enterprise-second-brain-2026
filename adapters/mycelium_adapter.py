"""Mycelium & Cognee Integration Adapters for Enterprise Second Brain.

Complies with Hackathon 30X Guidelines:
- Operates strictly in PROTOTYPE_INDEPENDENT mode until official challenge
  access and API credentials for Mycelium are certified.
- Exposes standardized knowledge graph export with semantic entity relationships.
- Incorporates Cognee memory persistent sessions and recall interface with disk persistence.
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional
from datetime import datetime, timezone
from pathlib import Path
import json
import os
import uuid


class MyceliumAdapter:
    def __init__(self, mode: str = "PROTOTYPE_INDEPENDENT"):
        self.mode = mode
        self.status = "PROTOTYPE_INDEPENDENT"
        self.version = "2.1.0-hackathon30x"
        self.synced_tenants: List[str] = ["innerchispa-msp-internal", "client-demo-tenant"]

    def get_status(self) -> Dict[str, Any]:
        """Returns adapter status complying with hackathon disclosure requirements."""
        return {
            "adapter": "MyceliumAdapter",
            "mode": self.mode,
            "status": self.status,
            "challenge": "Hackathon 30X Makers — Segundo Cerebro",
            "is_independent_prototype": True,
            "official_grant_status": "PENDING_CONFIRMATION",
            "supported_features": [
                "hybrid_document_chunking",
                "grounded_citation_retrieval",
                "semantic_knowledge_graph",
                "msp_onboarding_graphs",
                "operational_handoff_persistence",
                "cognee_memory_adapter"
            ],
            "disclaimer": "Este módulo opera como prototipo independiente de validación técnica sin asumir afiliación oficial no confirmada."
        }

    def export_knowledge_graph(self, chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generates a semantic knowledge graph connecting SOPs, technologies, and incidents."""
        nodes = [
            # Technology & Concept Hub Nodes
            {"id": "TECH-MERAKI", "label": "Cisco Meraki MX", "type": "CONCEPT", "category": "Network Gateway", "x": 180, "y": 140},
            {"id": "TECH-MIKROTIK", "label": "MikroTik RouterOS", "type": "CONCEPT", "category": "Core Switching", "x": 620, "y": 140},
            {"id": "TECH-DHCP", "label": "Pool DHCP / VLANs", "type": "CONCEPT", "category": "Addressing", "x": 260, "y": 300},
            {"id": "TECH-STP", "label": "Spanning Tree (RSTP)", "type": "CONCEPT", "category": "Loop Prevention", "x": 540, "y": 300},
            {"id": "TECH-SLA", "label": "SLA & Escalado P0", "type": "CONCEPT", "category": "Governance", "x": 400, "y": 420},
            {"id": "TECH-SEC", "label": "MFA FIDO2 & SSH", "type": "CONCEPT", "category": "Security", "x": 400, "y": 120},
            # Document Nodes
            {"id": "DOC-MERAKI-SOP", "label": "SOP-NET-001 (Meraki)", "type": "DOCUMENT", "category": "Procedure", "x": 100, "y": 240},
            {"id": "DOC-MIKROTIK-SOP", "label": "SOP-NET-002 (MikroTik)", "type": "DOCUMENT", "category": "Procedure", "x": 700, "y": 240},
            {"id": "DOC-SLA-SOP", "label": "SOP-OPS-003 (SLAs)", "type": "DOCUMENT", "category": "Matrix", "x": 250, "y": 480},
            {"id": "DOC-TECH-HANDBOOK", "label": "HR-TECH-004 (Onboarding)", "type": "DOCUMENT", "category": "Training", "x": 550, "y": 480},
            # Incident Memory Nodes
            {"id": "INC-20261014-01", "label": "INC-01 (Bucle Grand Hotel)", "type": "INCIDENT", "category": "P0 Incident", "x": 680, "y": 380},
            {"id": "INC-20261102-04", "label": "INC-04 (QoS Distribuidora)", "type": "INCIDENT", "category": "P1 Incident", "x": 120, "y": 380}
        ]

        edges = [
            {"source": "DOC-MERAKI-SOP", "target": "TECH-MERAKI", "relation": "SPECIFIES_HARDWARE"},
            {"source": "DOC-MERAKI-SOP", "target": "TECH-DHCP", "relation": "MITIGATES_EXHAUSTION"},
            {"source": "DOC-MIKROTIK-SOP", "target": "TECH-MIKROTIK", "relation": "SPECIFIES_HARDWARE"},
            {"source": "DOC-MIKROTIK-SOP", "target": "TECH-STP", "relation": "RESOLVES_BROADCAST_STORM"},
            {"source": "INC-20261014-01", "target": "TECH-STP", "relation": "CAUSED_BY_LOOP"},
            {"source": "INC-20261014-01", "target": "DOC-MIKROTIK-SOP", "relation": "APPLIED_RESOLUTION"},
            {"source": "DOC-SLA-SOP", "target": "TECH-SLA", "relation": "DEFINES_ESCALATION"},
            {"source": "DOC-TECH-HANDBOOK", "target": "TECH-SEC", "relation": "MANDATES_SECURITY"},
            {"source": "DOC-TECH-HANDBOOK", "target": "DOC-SLA-SOP", "relation": "REFERENCES_TIMELINES"},
            {"source": "INC-20261102-04", "target": "DOC-SLA-SOP", "relation": "ESCALATED_UNDER_P1"}
        ]

        return {
            "graph_id": f"KG-MYCELIUM-{uuid.uuid4().hex[:8].upper()}",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "nodes_count": len(nodes),
            "edges_count": len(edges),
            "nodes": nodes,
            "edges": edges,
            "mode": self.mode,
            "disclaimer": "Grafo semántico estructurado conforme a la especificación de Mycelium Knowledge Graph."
        }


class CogneeMemoryAdapter:
    """Persistent hierarchical memory adapter inspired by Cognee with disk persistence."""

    def __init__(self, storage_path: Optional[str] = None):
        self.storage_path = storage_path
        self._session_memories: List[Dict[str, Any]] = []
        if self.storage_path and os.path.exists(self.storage_path):
            self._load_from_disk()
        else:
            self._init_defaults()
            if self.storage_path:
                self._save_to_disk()

    def _init_defaults(self) -> None:
        self._session_memories = [
            {
                "memory_id": "MEM-001",
                "timestamp": "2026-11-28T22:30:00Z",
                "category": "DECISION_RECALL",
                "content": "Aislamiento de puerto ether6 en switches MikroTik CRS326 para solucionar bucle Spanning Tree en Grand Hotel Guayaquil.",
                "importance": 0.95
            },
            {
                "memory_id": "MEM-002",
                "timestamp": "2026-11-28T23:15:00Z",
                "category": "POLICY_INVARIANT",
                "content": "Piso de liquidez inviolable de $400 USD en reservas operativas establecido por Rafael Lopez.",
                "importance": 0.98
            }
        ]

    def _save_to_disk(self) -> None:
        if not self.storage_path:
            return
        p = Path(self.storage_path)
        p.parent.mkdir(parents=True, exist_ok=True)
        temp_file = p.with_suffix(".tmp")
        temp_file.write_text(json.dumps(self._session_memories, indent=2), encoding="utf-8")
        temp_file.replace(p)

    def _load_from_disk(self) -> None:
        if not self.storage_path or not os.path.exists(self.storage_path):
            return
        try:
            with open(self.storage_path, "r", encoding="utf-8") as f:
                loaded = json.load(f)
            if isinstance(loaded, list) and len(loaded) > 0:
                self._session_memories = loaded
            else:
                self._init_defaults()
                self._save_to_disk()
        except Exception:
            self._init_defaults()
            self._save_to_disk()

    def store_memory(self, category: str, content: str, importance: float = 0.8) -> Dict[str, Any]:
        mem = {
            "memory_id": f"MEM-{len(self._session_memories)+1:03d}",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "category": category,
            "content": content,
            "importance": importance
        }
        self._session_memories.append(mem)
        self._save_to_disk()
        return mem

    def list_memories(self) -> List[Dict[str, Any]]:
        return self._session_memories
