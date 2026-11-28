"""FastAPI Server for 30X Enterprise Second Brain (Mycelium Challenge).

Runs on port 8156 on AMD 1.5 (or fallback controller Intel 1.4).
Exposes REST endpoints for the 3 critical use cases, grounded citations,
and cryptographic audit ledger.
"""

from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
from typing import Any, Dict, List, Optional

from core.audit_ledger import AuditLedger
from ingestion.chunker import DocumentChunker
from retrieval.search_engine import GroundedSearchEngine
from adapters.qwen_brain_adapter import QwenBrainAdapter
from adapters.mycelium_adapter import MyceliumAdapter
from use_cases.technical_diagnostics import TechnicalDiagnosticsEngine
from use_cases.employee_onboarding import EmployeeOnboardingEngine
from use_cases.continuity_handoff import OperationalContinuityEngine

app = FastAPI(
    title="30X Enterprise Second Brain — Mycelium Challenge",
    description="Guided enterprise onboarding, grounded technical diagnostics, and operational continuity for MSP operations.",
    version="1.0.0"
)

# Initialize subsystems
DOCS_DIR = Path(__file__).resolve().parent.parent / "data" / "synthetic_docs"
STATIC_DIR = Path(__file__).resolve().parent.parent / "frontend"

audit_ledger = AuditLedger()
chunker = DocumentChunker()
chunks = chunker.ingest_directory(str(DOCS_DIR))
search_engine = GroundedSearchEngine(chunks)
qwen = QwenBrainAdapter()
mycelium = MyceliumAdapter(mode="PROTOTYPE_INDEPENDENT")

diagnostics_engine = TechnicalDiagnosticsEngine(search_engine, qwen, audit_ledger)
onboarding_engine = EmployeeOnboardingEngine(search_engine, qwen, audit_ledger)
continuity_engine = OperationalContinuityEngine(search_engine, qwen, audit_ledger)


# Request schemas
class DiagnosisRequest(BaseModel):
    client: str
    symptoms: str
    severity_hint: Optional[str] = "P1"


class SearchRequest(BaseModel):
    query: str
    top_k: Optional[int] = 3


class OnboardingValidationRequest(BaseModel):
    employee_id: str
    question: str
    technician_answer: str


class HandoffRequest(BaseModel):
    shift_lead: Optional[str] = "Rafael Lopez (Lead DevOps)"
    target_shift: Optional[str] = "Turno Noche NOC (22:00 - 06:00 UTC)"
    notes_input: Optional[str] = ""


@app.get("/api/status")
def get_status():
    audit_report = audit_ledger.verify_chain_integrity()
    return {
        "service": "30x-enterprise-second-brain-2026",
        "challenge": "Hackathon 30X Makers — Segundo Cerebro",
        "entity": "InnerChispa AI Labs",
        "mode": mycelium.mode,
        "is_prototype_independent": True,
        "inference_engine": "QuantTrio/Qwen3-Coder-30B-A3B-Instruct-AWQ (AMD ROCm / vLLM)",
        "documents_indexed": len(set(c.file_path for c in chunks)),
        "chunks_indexed": len(chunks),
        "audit_ledger_blocks": len(audit_ledger.chain),
        "audit_ledger_valid": audit_report.get("valid", False),
        "use_cases_active": [
            "Use Case A: Diagnóstico Técnico con Citación Exacta",
            "Use Case B: Onboarding de Técnicos y Validación de Conocimiento",
            "Use Case C: Continuidad Operacional y Memoria de Incidentes"
        ]
    }


@app.get("/api/knowledge/chunks")
def get_chunks():
    return {
        "count": len(chunks),
        "chunks": [c.to_dict() for c in chunks]
    }


@app.post("/api/knowledge/search")
def search_knowledge(req: SearchRequest):
    results = search_engine.search(req.query, top_k=req.top_k or 3)
    return {
        "query": req.query,
        "results_count": len(results),
        "results": [
            {
                "chunk": chunk.to_dict(),
                "citation": citation.to_dict()
            }
            for chunk, citation in results
        ]
    }


@app.post("/api/diagnose")
def run_diagnosis(req: DiagnosisRequest):
    diag = diagnostics_engine.diagnose_issue(
        client=req.client,
        symptoms=req.symptoms,
        severity_hint=req.severity_hint or "P1"
    )
    return diag.to_dict()


@app.get("/api/onboarding/{employee_id}")
def get_onboarding(employee_id: str, role: Optional[str] = "Junior MSP Support Engineer"):
    curriculum = onboarding_engine.get_or_create_curriculum(employee_id, role or "Junior MSP Support Engineer")
    return curriculum.to_dict()


@app.post("/api/onboarding/validate")
def validate_onboarding(req: OnboardingValidationRequest):
    result = onboarding_engine.validate_technician_knowledge(
        employee_id=req.employee_id,
        question=req.question,
        technician_answer=req.technician_answer
    )
    return result


@app.post("/api/handoff/generate")
def generate_handoff(req: HandoffRequest):
    handoff = continuity_engine.generate_shift_handoff(
        shift_lead=req.shift_lead or "Rafael Lopez (Lead DevOps)",
        target_shift=req.target_shift or "Turno Noche NOC (22:00 - 06:00 UTC)",
        notes_input=req.notes_input or ""
    )
    return handoff.to_dict()


@app.get("/api/handoff/history")
def get_handoff_history():
    return continuity_engine.get_handoff_history()


@app.get("/api/mycelium/graph")
def get_mycelium_graph():
    return mycelium.export_knowledge_graph([c.to_dict() for c in chunks])


@app.get("/api/audit-trail")
def get_audit_trail():
    verification = audit_ledger.verify_chain_integrity()
    return {
        "chain_length": len(audit_ledger.chain),
        "integrity_verified": verification.get("valid", False),
        "verification_report": verification,
        "blocks": audit_ledger.chain
    }


@app.get("/", response_class=HTMLResponse)
def serve_dashboard():
    index_file = STATIC_DIR / "index.html"
    if not index_file.exists():
        return HTMLResponse("<h1>30X Enterprise Second Brain - Loading...</h1>")
    return HTMLResponse(index_file.read_text(encoding="utf-8"))
