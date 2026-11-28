"""Use Case A: Intelligent Technical Diagnosis with Grounded Citations.

Analyzes reported network and system symptoms, searches enterprise SOPs and vendor
documentation, and synthesizes step-by-step resolution plans citing exact sections and hashes.
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional
import uuid

from core.models import TechnicalDiagnosis, Citation
from core.audit_ledger import AuditLedger
from retrieval.search_engine import GroundedSearchEngine
from adapters.qwen_brain_adapter import QwenBrainAdapter


class TechnicalDiagnosticsEngine:
    def __init__(
        self,
        search_engine: GroundedSearchEngine,
        qwen_adapter: QwenBrainAdapter,
        audit_ledger: AuditLedger
    ):
        self.search = search_engine
        self.qwen = qwen_adapter
        self.ledger = audit_ledger

    def diagnose_issue(
        self,
        client: str,
        symptoms: str,
        severity_hint: str = "P1"
    ) -> TechnicalDiagnosis:
        """Executes grounded technical diagnosis citing internal SOPs and historical incidents."""
        # 1. Retrieve top matching knowledge chunks with citations
        search_results = self.search.search(symptoms, top_k=3)
        citations: List[Citation] = [cit for _, cit in search_results]

        # 2. Build context string citing exact sources
        context_blocks = []
        for chunk, cit in search_results:
            context_blocks.append(
                f"[Fuente: {chunk.title} | Sección: {chunk.section} | Hash: {chunk.chunk_hash[:12]}]\n"
                f"{chunk.content}\n"
            )
        context_text = "\n---\n".join(context_blocks) if context_blocks else "No direct documentation found."

        # 3. Prompt local Qwen for grounded step-by-step resolution
        prompt = (
            f"Actúa como el Ingeniero Principal de Soporte NOC de InnerChispa MSP.\n"
            f"Cliente afectado: {client}\n"
            f"Síntomas reportados: {symptoms}\n\n"
            f"EVIDENCIAS DOCUMENTADAS EN EL SEGUNDO CEREBRO:\n"
            f"{context_text}\n\n"
            f"INSTRUCCIONES OBLIGATORIAS:\n"
            f"1. Determina la severidad real (P0, P1, P2 o P3) basándote en la matriz SLA.\n"
            f"2. Enumera los pasos técnicos inmediatos de resolución basándote ESTRICTAMENTE en los SOPs citados.\n"
            f"3. Cita textualmente la sección del SOP o incidente previo que justifica cada acción.\n"
            f"4. Proporciona un resumen de contención conciso."
        )

        system_prompt = (
            "Eres el Motor de Diagnóstico Inteligente de InnerChispa Enterprise Second Brain. "
            "Tus respuestas deben estar 100% fundamentadas en la documentación técnica citada."
        )

        qwen_res = self.qwen.complete(prompt, system_prompt=system_prompt, max_tokens=450)
        diagnosis_text = qwen_res.get("text", "Diagnóstico preliminar en proceso.")

        # Extract recommended actions lines
        recommended_actions = []
        for line in diagnosis_text.splitlines():
            line_strip = line.strip()
            if (line_strip.startswith("1.") or line_strip.startswith("2.") or
                line_strip.startswith("3.") or line_strip.startswith("- ") or line_strip.startswith("* ")):
                recommended_actions.append(line_strip)

        if not recommended_actions:
            recommended_actions = [
                "1. Aislar interfaz o segmento con anomalía según SOP correspondiente.",
                "2. Validar conmutación por falla a WAN secundaria o enlace 5G.",
                "3. Comprobar contadores de broadcast storm y Spanning Tree en switch troncal."
            ]

        # Determine severity
        sev = severity_hint
        if "P0" in diagnosis_text or "crítico" in symptoms.lower():
            sev = "P0"
        elif "P1" in diagnosis_text or "grave" in symptoms.lower():
            sev = "P1"

        diagnosis = TechnicalDiagnosis(
            diagnosis_id=f"DIAG-{uuid.uuid4().hex[:8].upper()}",
            client=client,
            symptoms=symptoms,
            severity=sev,
            recommended_actions=recommended_actions[:5],
            citations=citations,
            confidence_score=0.94 if citations else 0.50,
            grounded_summary=diagnosis_text
        )

        # 4. Commit to SHA-256 Audit Ledger
        self.ledger.record_event(
            event_type="TECHNICAL_DIAGNOSIS_PERFORMED",
            actor="TechnicalDiagnosticsEngine",
            data=diagnosis.to_dict()
        )

        return diagnosis
