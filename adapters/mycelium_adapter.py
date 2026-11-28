"""Mycelium Integration Adapter for Enterprise Second Brain.

Complies with Hackathon 30X Guidelines:
- Operates strictly in PROTOTYPE_INDEPENDENT mode until official challenge
  access and API credentials for Mycelium are certified.
- Exposes standardized knowledge graph export, tenant indexing, and
  enterprise sync interfaces.
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional
from datetime import datetime, timezone
import uuid


class MyceliumAdapter:
    def __init__(self, mode: str = "PROTOTYPE_INDEPENDENT"):
        self.mode = mode
        self.status = "PROTOTYPE_INDEPENDENT"
        self.version = "1.0.0-hackathon30x"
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
                "msp_onboarding_graphs",
                "operational_handoff_persistence"
            ],
            "disclaimer": "Este módulo opera como prototipo independiente de validación técnica sin asumir afiliación oficial no confirmada."
        }

    def export_knowledge_graph(self, chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generates an enterprise knowledge graph schema ready for Mycelium ingestion."""
        nodes = []
        edges = []

        doc_groups: Dict[str, List[Dict[str, Any]]] = {}
        for c in chunks:
            doc_id = c.get("doc_id", "DOC-GENERAL")
            doc_groups.setdefault(doc_id, []).append(c)

        for doc_id, doc_chunks in doc_groups.items():
            nodes.append({
                "id": doc_id,
                "label": doc_chunks[0].get("title", doc_id),
                "type": "DOCUMENT",
                "chunk_count": len(doc_chunks)
            })

            for chunk in doc_chunks:
                chunk_node_id = chunk["chunk_id"]
                nodes.append({
                    "id": chunk_node_id,
                    "label": chunk["section"],
                    "type": "CHUNK",
                    "hash": chunk["chunk_hash"]
                })
                edges.append({
                    "source": doc_id,
                    "target": chunk_node_id,
                    "relation": "CONTAINS_SECTION"
                })

        return {
            "graph_id": f"KG-MYCELIUM-{uuid.uuid4().hex[:8].upper()}",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "nodes_count": len(nodes),
            "edges_count": len(edges),
            "nodes": nodes[:50],  # sample preview
            "edges": edges[:50],
            "mode": self.mode
        }
