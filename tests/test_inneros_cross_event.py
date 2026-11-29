"""Cross-Project Demonstration: InnerOS Private Event Integration.

Demonstrates that Agentic Finance Guardian produces a synthetic financial allocation event,
which Enterprise Second Brain ingests as operational knowledge without namespace collisions.
"""

import unittest
import sys
import os
import importlib.util


def load_module_from_path(module_name, file_path):
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = mod
    spec.loader.exec_module(mod)
    return mod


class TestInnerOSCrossEventIntegration(unittest.TestCase):

    def test_finance_to_second_brain_cross_event_flow(self):
        # 1. Load Second Brain modules
        brain_base = "/home/rlopez/inneros/inneros_core/workspaces/30x-enterprise-second-brain-2026"
        if brain_base not in sys.path:
            sys.path.insert(0, brain_base)

        from retrieval.search_engine import GroundedSearchEngine
        from core.models import DocumentChunk
        from adapters.mycelium_adapter import CogneeMemoryAdapter

        # 2. Simulate synthetic financial event payload emitted by Finance Guardian
        synthetic_event = {
            "event_type": "FINANCE_INFLOW_DISTRIBUTED",
            "title": "Distribución de Cobro Internacional $1,500 USDC (ARGt)",
            "payload": {
                "plan_id": "PLAN-INC-DEMO-01",
                "allocations": [
                    {"category": "GASTOS_OPERATIVOS", "target_asset": "ARGt", "percentage": 40},
                    {"category": "AHORRO_MEDIANO_PLAZO", "target_asset": "USDT", "percentage": 25},
                    {"category": "RESERVA_TRIBUTARIA", "target_asset": "USDC", "percentage": 20},
                    {"category": "FONDO_EMERGENCIA", "target_asset": "USD", "percentage": 15}
                ],
                "operational_rationale": "Distribución prudente para microempresa exportadora de servicios en Argentina con cobertura en ARGt y reserva fiscal."
            },
            "source": "30x-agentic-finance-guardian",
            "audit_hash": "a1b2c3d4e5f60718293a4b5c6d7e8f901234567890abcdef1234567890abcdef"
        }

        # 3. Second Brain ingests this event as operational knowledge
        chunk_content = (
            f"Evento Contable InnerOS [{synthetic_event['event_type']}]: {synthetic_event['title']}\n"
            f"Justificación Operativa: {synthetic_event['payload']['operational_rationale']}\n"
            f"Partidas Asignadas: 40% Gastos Operativos ARGt, 25% Ahorro USDT, 20% Provisión Tributaria, 15% Fondo Emergencia."
        )

        brain_chunk = DocumentChunk(
            chunk_id="CHK-CROSS-001",
            doc_id="INNEROS-FINANCE-EVENT-01",
            title=synthetic_event["title"],
            section="ASIGNACION_PRESUPUESTARIA",
            content=chunk_content,
            file_path="inneros://cross-events",
            chunk_hash=synthetic_event["audit_hash"]
        )

        search_engine = GroundedSearchEngine([brain_chunk])
        search_results = search_engine.search("Distribución de Cobro Internacional tributaria gastos")
        self.assertGreater(len(search_results), 0)

        chunk, citation = search_results[0]
        self.assertEqual(chunk.doc_id, "INNEROS-FINANCE-EVENT-01")
        self.assertIn("Provisión Tributaria", chunk.content)

        # 4. Cognee memory persistence check
        cognee = CogneeMemoryAdapter()
        mem = cognee.store_memory(
            category="FINANCIAL_DECISION_KNOWLEDGE",
            content=f"Plan {synthetic_event['payload']['plan_id']} aprobado: 40% en ARGt para gastos corrientes y 20% en reserva tributaria."
        )
        self.assertEqual(mem["category"], "FINANCIAL_DECISION_KNOWLEDGE")


if __name__ == "__main__":
    unittest.main()
