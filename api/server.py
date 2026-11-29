"""FastAPI Server for 30X Enterprise Second Brain (Mycelium Challenge).

Runs on port 8156 on AMD 1.5 (or fallback controller Intel 1.4).
Exposes REST endpoints for:
- 9 SaaS navigation views (Overview, Ask Brain, KB, Graph, Diag, Onboarding, Handoff, Memory, Integrations)
- Grounded citations & tamper-detection audit ledger
- Guided Enterprise Onboarding with department, role, objectives and doc source selection
- Persistent memory across restarts (Audit ledger, Cognee memories, Onboarding profiles, Shift handoffs)
- InnerOS Private Capability Manifest and Cross-Event Ingestion
"""

from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
from typing import Any, Dict, List, Optional
import time
import uuid

from core.models import DocumentChunk
from core.audit_ledger import AuditLedger
from ingestion.chunker import DocumentChunker
from retrieval.search_engine import GroundedSearchEngine
from adapters.qwen_brain_adapter import QwenBrainAdapter
from adapters.mycelium_adapter import MyceliumAdapter, CogneeMemoryAdapter
from use_cases.technical_diagnostics import TechnicalDiagnosticsEngine
from use_cases.employee_onboarding import EmployeeOnboardingEngine
from use_cases.continuity_handoff import OperationalContinuityEngine

app = FastAPI(
    title="30X Enterprise Second Brain — Mycelium Challenge",
    description="Guided enterprise onboarding, grounded technical diagnostics, and operational continuity for MSP operations.",
    version="2.1.0"
)

START_TIME = time.time()
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DOCS_DIR = DATA_DIR / "synthetic_docs"
STATIC_DIR = Path(__file__).resolve().parent.parent / "frontend"

LEDGER_FILE = str(DATA_DIR / "audit_ledger.json")
MEMORY_FILE = str(DATA_DIR / "memory_sessions.json")
HANDOFF_FILE = str(DATA_DIR / "handoff_history.json")
ONBOARDING_FILE = str(DATA_DIR / "onboarding_profiles.json")

audit_ledger = AuditLedger(ledger_file=LEDGER_FILE)
chunker = DocumentChunker()
chunks = chunker.ingest_directory(str(DOCS_DIR))
search_engine = GroundedSearchEngine(chunks)
qwen = QwenBrainAdapter()
mycelium = MyceliumAdapter(mode="PROTOTYPE_INDEPENDENT")
cognee_memory = CogneeMemoryAdapter(storage_path=MEMORY_FILE)

diagnostics_engine = TechnicalDiagnosticsEngine(search_engine, qwen, audit_ledger)
onboarding_engine = EmployeeOnboardingEngine(search_engine, qwen, audit_ledger, storage_path=ONBOARDING_FILE)
continuity_engine = OperationalContinuityEngine(search_engine, qwen, audit_ledger, storage_path=HANDOFF_FILE)


# Request Schemas
class AskBrainRequest(BaseModel):
    query: str
    top_k: Optional[int] = 3


class DiagnosisRequest(BaseModel):
    client: str
    symptoms: str
    severity_hint: Optional[str] = "P1"


class OnboardingValidationRequest(BaseModel):
    employee_id: str
    question: str
    technician_answer: str


class OnboardingSetupRequest(BaseModel):
    employee_id: Optional[str] = "TECH-042"
    department: str
    role: str
    objectives: List[str]
    document_sources: List[str]


class HandoffRequest(BaseModel):
    shift_lead: Optional[str] = "Rafael Lopez (Lead DevOps & NetEng)"
    target_shift: Optional[str] = "Turno Noche NOC (22:00 - 06:00 UTC)"
    notes_input: Optional[str] = ""


class SearchRequest(BaseModel):
    query: str
    top_k: Optional[int] = 3


class MemoryStoreRequest(BaseModel):
    category: Optional[str] = "INCIDENT_LEARNING"
    content: Optional[str] = ""
    importance: Optional[float] = 0.8
    session_id: Optional[str] = None
    session_type: Optional[str] = None
    user_role: Optional[str] = None
    department: Optional[str] = None
    messages: Optional[List[Dict[str, Any]]] = None
    insights: Optional[List[str]] = None


class InnerOSIngestEvent(BaseModel):
    event_type: str
    title: str
    payload: Dict[str, Any]
    source: Optional[str] = "30x-agentic-finance-guardian"


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "30x-enterprise-second-brain-2026",
        "uptime_seconds": round(time.time() - START_TIME, 1),
        "host": "ralfiia-amd",
        "port": 8156,
        "mode": mycelium.mode,
        "qwen_vllm_loopback": "http://127.0.0.1:8000/v1"
    }


@app.get("/api/inneros/manifest")
def inneros_manifest():
    return {
        "manifest_version": "1.0",
        "service_name": "enterprise-second-brain",
        "description": "InnerOS Enterprise Second Brain for MSP Operations, Technical Diagnostics and Incident Memory",
        "ecosystem": "InnerChispa AI Labs",
        "runtime": {
            "node": "ralfiia-amd (192.168.1.5)",
            "port": 8156,
            "gpu": "AMD Radeon AI PRO R9700 (32GB VRAM)",
            "model": "QuantTrio/Qwen3-Coder-30B-A3B-Instruct-AWQ"
        },
        "capabilities": [
            "grounded_technical_diagnosis",
            "sop_and_incident_indexing",
            "technician_onboarding_evaluation",
            "operational_shift_continuity",
            "semantic_knowledge_graph_export",
            "cross_event_ingestion"
        ],
        "events_emitted": [
            "DIAGNOSIS_COMPLETED",
            "SHIFT_HANDOFF_SEALED",
            "KNOWLEDGE_INGESTED"
        ],
        "events_consumed": [
            "FINANCE_INFLOW_DISTRIBUTED",
            "INNEROS_INCIDENT_ESCALATION"
        ]
    }


@app.post("/api/inneros/ingest-event")
def ingest_external_event(evt: InnerOSIngestEvent):
    """Cross-Project Integration: Ingests events (e.g. Finance Guardian allocations) into the Brain."""
    content = f"Evento Externo [{evt.event_type}] de {evt.source}: {evt.title}\nDetalles: {evt.payload}"
    new_chunk = DocumentChunk(
        chunk_id=f"CHK-EXT-{uuid.uuid4().hex[:6].upper()}",
        doc_id=f"EXT-{evt.event_type}",
        title=f"Evento Cruzado: {evt.title}",
        section=evt.event_type,
        content=content,
        file_path="inneros://cross-events",
        chunk_hash=uuid.uuid4().hex,
        char_count=len(content),
        metadata=evt.payload
    )
    chunks.append(new_chunk)
    search_engine.add_chunks([new_chunk])
    cognee_memory.store_memory("INNEROS_CROSS_EVENT", f"Ingestado evento {evt.event_type}: {evt.title}", importance=0.85)
    audit_ledger.record_event("CROSS_EVENT_INGESTED", evt.source or "inneros-bus", {"event_type": evt.event_type, "title": evt.title})
    return {"status": "SUCCESS", "chunk_id": new_chunk.chunk_id, "indexed_chunks": len(chunks)}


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
        "memory_items_count": len(cognee_memory.list_memories())
    }


@app.post("/api/brain/ask")
def ask_brain(req: AskBrainRequest):
    """Conversational assistant querying the brain with grounded citations & insufficient info check."""
    results = search_engine.search(req.query, top_k=req.top_k or 3)
    if not results:
        return {
            "query": req.query,
            "has_sufficient_information": False,
            "answer": "No se encontraron manuales, SOPs ni registros de incidentes que sustenten la consulta con el rigor requerido. Se recomienda consultar al Ingeniero Senior o revisar los manuales vigentes.",
            "consulted_sources": [],
            "citations": []
        }

    citations = [cit.to_dict() for _, cit in results]
    context = "\n\n".join([f"Fuente: {c.title} ({c.section}):\n{c.content}" for c, _ in results])

    prompt = (
        f"Eres el Segundo Cerebro Empresarial de InnerChispa MSP.\n"
        f"Pregunta del colaborador: {req.query}\n\n"
        f"EVIDENCIAS ENCONTRADAS EN LA BASE DE CONOCIMIENTO:\n{context}\n\n"
        f"Responde de manera estructurada, clara y concisa en 2 párrafos. "
        f"Cita las fuentes y procedimientos exactos que sustentan cada punto."
    )
    qwen_res = qwen.complete(prompt, max_tokens=350)

    return {
        "query": req.query,
        "has_sufficient_information": True,
        "answer": qwen_res.get("text", "Respuesta fundamentada en la documentación citada."),
        "latency_seconds": qwen_res.get("latency_seconds", 0.0),
        "consulted_sources": list(set([c.title for c, _ in results])),
        "citations": citations
    }


@app.get("/api/knowledge/chunks")
def get_chunks():
    return {
        "count": len(chunks),
        "chunks": [c.to_dict() for c in chunks]
    }


@app.get("/api/knowledge/graph")
def get_knowledge_graph():
    return mycelium.export_knowledge_graph([c.to_dict() for c in chunks])


@app.post("/api/knowledge/search")
def search_knowledge(req: SearchRequest):
    results = search_engine.search(req.query, top_k=req.top_k or 3)
    return {
        "query": req.query,
        "results_count": len(results),
        "results": [
            {"chunk": chunk.to_dict(), "citation": citation.to_dict()}
            for chunk, citation in results
        ]
    }



@app.post("/api/diagnostics/solve")
def solve_diagnostic_alias(req: dict):
    symptoms = req.get("incident_description") or req.get("symptoms") or "Incidente general"
    client = req.get("client") or "AceroAndino"
    diag = diagnostics_engine.diagnose_issue(
        client=client,
        symptoms=symptoms,
        severity_hint="P1"
    )
    return diag.to_dict()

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


@app.post("/api/onboarding/setup")
def setup_onboarding(req: OnboardingSetupRequest):
    res = onboarding_engine.setup_guided_onboarding(
        employee_id=req.employee_id or "TECH-042",
        department=req.department,
        role=req.role,
        objectives=req.objectives,
        document_sources=req.document_sources
    )
    return res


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
        shift_lead=req.shift_lead or "Rafael Lopez (Lead DevOps & NetEng)",
        target_shift=req.target_shift or "Turno Noche NOC (22:00 - 06:00 UTC)",
        notes_input=req.notes_input or ""
    )
    return handoff.to_dict()


@app.get("/api/handoff/history")
def get_handoff_history():
    return continuity_engine.list_handoffs()


@app.get("/api/memory/sessions")
def get_memory_sessions():
    return {
        "provider": "Cognee Memory Hierarchical Store (Prototype with Disk Persistence)",
        "memories": cognee_memory.list_memories()
    }


@app.post("/api/memory/sessions")
def store_memory_session(req: MemoryStoreRequest):
    cat = req.category or req.session_type or "INCIDENT_LEARNING"
    body = req.content
    if not body and req.insights:
        body = " | ".join(req.insights)
    elif not body and req.messages:
        body = str(req.messages)
    mem = cognee_memory.store_memory(
        category=cat,
        content=body or "Aprendizaje operativo verificado",
        importance=req.importance or 0.8
    )
    if req.session_id:
        mem["session_id"] = req.session_id
    return mem


@app.get("/api/integrations")
def get_integrations():
    return {
        "integrations": [
            {
                "name": "Mycelium Knowledge Graph API",
                "mode": "PROTOTYPE_INDEPENDENT",
                "status": "OPERATIONAL_SANDBOX",
                "description": "Generador de grafos de entidades semánticas conforme a la especificación de Mycelium Knowledge Graph.",
                "is_simulated": True
            },
            {
                "name": "Cognee Memory Layer",
                "mode": "LOCAL_HIERARCHICAL_RECALL",
                "status": "ACTIVE_PERSISTENT",
                "description": "Almacenamiento persistente de decisiones y contexto histórico entre turnos.",
                "is_simulated": True
            },
            {
                "name": "InnerOS Event Bus Bridge",
                "mode": "BIDIRECTIONAL_CROSS_EVENT",
                "status": "CONNECTED_READY",
                "description": "Ingesta automática de eventos contables y alertas de infraestructura de InnerOS.",
                "is_simulated": False
            }
        ]
    }


@app.get("/api/audit-trail")
def get_audit_trail():
    verification = audit_ledger.verify_chain_integrity()
    return {
        "chain_length": len(audit_ledger.chain),
        "integrity_verified": verification.get("valid", False),
        "mechanism_notice": "Algoritmo SHA-256 opera como detector matemático de manipulación y trazabilidad de registros.",
        "verification_report": verification,
        "blocks": audit_ledger.chain
    }


@app.get("/", response_class=HTMLResponse)
def serve_dashboard():
    index_file = STATIC_DIR / "index.html"
    if not index_file.exists():
        return HTMLResponse("<h1>30X Enterprise Second Brain - Loading...</h1>")
    return HTMLResponse(index_file.read_text(encoding="utf-8"))
