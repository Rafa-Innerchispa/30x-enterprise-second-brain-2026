"""Automated Test Suite for 30X Enterprise Second Brain (Mycelium Challenge)."""

import unittest
import sys
import os
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.models import DocumentChunk, Citation, TechnicalDiagnosis, OnboardingCurriculum, OperationalHandoff
from core.audit_ledger import AuditLedger
from ingestion.chunker import DocumentChunker
from retrieval.search_engine import GroundedSearchEngine
from adapters.qwen_brain_adapter import QwenBrainAdapter
from adapters.mycelium_adapter import MyceliumAdapter, CogneeMemoryAdapter
from use_cases.technical_diagnostics import TechnicalDiagnosticsEngine
from use_cases.employee_onboarding import EmployeeOnboardingEngine
from use_cases.continuity_handoff import OperationalContinuityEngine


class TestEnterpriseSecondBrain(unittest.TestCase):

    def setUp(self):
        self.docs_dir = Path(__file__).resolve().parent.parent / "data" / "synthetic_docs"
        self.chunker = DocumentChunker()
        self.chunks = self.chunker.ingest_directory(str(self.docs_dir))
        self.search_engine = GroundedSearchEngine(self.chunks)
        self.qwen = QwenBrainAdapter()
        self.ledger = AuditLedger()

    def test_document_ingestion_and_chunk_hashing(self):
        """Verifies markdown & JSON parsing, SHA-256 chunk hashing, and metadata."""
        self.assertGreater(len(self.chunks), 5)
        for c in self.chunks:
            self.assertTrue(len(c.chunk_hash) == 64)
            self.assertTrue(c.chunk_id.startswith("CHK-"))
            self.assertGreater(len(c.content), 20)

    def test_grounded_search_and_citations(self):
        """Verifies search results extract exact quotes and produce valid citations."""
        results = self.search_engine.search("Meraki DHCP pool exhausted VLAN 10", top_k=2)
        self.assertGreater(len(results), 0)
        chunk, citation = results[0]
        self.assertIn("cisco_meraki", chunk.file_path)
        self.assertIn("DHCP pool exhausted", chunk.content)
        self.assertGreater(len(citation.quote), 10)
        self.assertEqual(citation.chunk_hash, chunk.chunk_hash)

    def test_use_case_a_technical_diagnostics(self):
        """Verifies symptom analysis, SOP grounding, and audit ledger commit."""
        diag_engine = TechnicalDiagnosticsEngine(self.search_engine, self.qwen, self.ledger)
        diag = diag_engine.diagnose_issue(
            client="Grand Hotel Guayaquil",
            symptoms="Estaciones no reciben IP en VLAN 10 y pool DHCP agotado"
        )
        self.assertTrue(diag.diagnosis_id.startswith("DIAG-"))
        self.assertGreater(len(diag.citations), 0)
        self.assertGreater(len(diag.recommended_actions), 0)
        self.assertEqual(diag.client, "Grand Hotel Guayaquil")

    def test_use_case_b_employee_onboarding_and_validation(self):
        """Verifies curriculum creation, guided setup, and automated knowledge validation."""
        onboarding = EmployeeOnboardingEngine(self.search_engine, self.qwen, self.ledger)
        curriculum = onboarding.get_or_create_curriculum("TECH-099", "Junior NOC Engineer")
        self.assertEqual(curriculum.employee_id, "TECH-099")
        self.assertGreater(len(curriculum.modules), 1)

        # Guided Onboarding Setup
        setup_res = onboarding.setup_guided_onboarding(
            employee_id="TECH-099",
            department="Ingeniería de Redes & MSP",
            role="N2 Escalation Specialist",
            objectives=["Reducción de MTTR < 15 min", "Aislamiento bucles STP"],
            document_sources=["SOP-NET-001 (Meraki)", "SOP-NET-002 (MikroTik)"]
        )
        self.assertEqual(setup_res["role"], "N2 Escalation Specialist")
        self.assertGreater(len(setup_res["curriculum"]["modules"]), 1)

        val_res = onboarding.validate_technician_knowledge(
            employee_id="TECH-099",
            question="¿Qué hacer si se agota el pool DHCP en Meraki MX?",
            technician_answer="Reducir el tiempo de concesión de 1 día a 4 horas y expandir la máscara a /23."
        )
        self.assertTrue(val_res["passed"])
        self.assertGreater(len(val_res["grounded_citations"]), 0)

    def test_use_case_c_operational_continuity_handoff(self):
        """Verifies incident recall from senior engineers and sealed shift changeover."""
        continuity = OperationalContinuityEngine(self.search_engine, self.qwen, self.ledger)
        handoff = continuity.generate_shift_handoff(
            shift_lead="Rafael Lopez (Lead DevOps)",
            target_shift="Turno Noche NOC",
            notes_input="Monitorear switches MikroTik tras resolución de Spanning Tree."
        )
        self.assertTrue(handoff.handoff_id.startswith("HND-"))
        self.assertTrue(len(handoff.audit_hash) == 64)
        self.assertGreater(len(handoff.critical_warnings), 0)

    def test_mycelium_adapter_prototype_independent(self):
        """Verifies Mycelium adapter disclosure and knowledge graph generation."""
        adapter = MyceliumAdapter()
        status = adapter.get_status()
        self.assertEqual(status["status"], "PROTOTYPE_INDEPENDENT")
        self.assertTrue(status["is_independent_prototype"])

        kg = adapter.export_knowledge_graph([c.to_dict() for c in self.chunks])
        self.assertIn("graph_id", kg)
        self.assertGreater(kg["nodes_count"], 0)

    def test_audit_ledger_integrity_and_tampering(self):
        """Verifies immutable SHA-256 chain and tampering detection."""
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tf:
            temp_path = tf.name

        try:
            ledger = AuditLedger(temp_path)
            ledger.record_event("DIAG_EVENT", "DiagEngine", {"status": "OK"})
            ledger.record_event("HANDOFF_EVENT", "HandoffEngine", {"status": "SEALED"})
            self.assertTrue(ledger.verify_chain_integrity()["valid"])

            # Tamper
            ledger.chain[1]["data"]["status"] = "TAMPERED"
            self.assertFalse(ledger.verify_chain_integrity()["valid"])
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    def test_disk_persistence_across_reloads(self):
        """Verifies persistence of audit ledger and memories across simulated reboots."""
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tf:
            temp_ledger = tf.name
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tf2:
            temp_mem = tf2.name

        try:
            # 1. First session
            ledger1 = AuditLedger(temp_ledger)
            ledger1.record_event("BOOT_1", "SysInit", {"status": "INITIALIZED"})
            ledger1.record_event("EVENT_A", "Operator", {"action": "check_network"})

            mem1 = CogneeMemoryAdapter(temp_mem)
            mem1.store_memory("TEST_CAT", "Decision memory point", importance=0.9)

            # 2. Simulate process restart by reloading from disk
            ledger2 = AuditLedger(temp_ledger)
            self.assertEqual(len(ledger2.chain), 3)
            self.assertEqual(ledger2.chain[-1]["event_type"], "EVENT_A")
            self.assertTrue(ledger2.verify_chain_integrity()["valid"])

            mem2 = CogneeMemoryAdapter(temp_mem)
            recalled = [m for m in mem2.list_memories() if m.get("category") == "TEST_CAT"]
            self.assertEqual(len(recalled), 1)
            self.assertEqual(recalled[0]["content"], "Decision memory point")
        finally:
            if os.path.exists(temp_ledger):
                os.remove(temp_ledger)
            if os.path.exists(temp_mem):
                os.remove(temp_mem)


if __name__ == "__main__":
    unittest.main()
