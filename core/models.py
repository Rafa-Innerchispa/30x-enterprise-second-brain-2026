"""Domain Models for 30X Enterprise Second Brain (Mycelium Challenge).

Defines document chunks with cryptographic provenance, diagnostic tickets,
onboarding modules, and operational continuity handoffs.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional
import uuid


def now_utc_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class Citation:
    file_path: str
    section: str
    doc_id: str
    chunk_hash: str
    quote: str
    relevance_score: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "file_path": self.file_path,
            "section": self.section,
            "doc_id": self.doc_id,
            "chunk_hash": self.chunk_hash,
            "quote": self.quote,
            "relevance_score": round(self.relevance_score, 3)
        }


@dataclass
class DocumentChunk:
    chunk_id: str
    doc_id: str
    title: str
    section: str
    content: str
    file_path: str
    chunk_hash: str
    char_count: int = 0
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "chunk_id": self.chunk_id,
            "doc_id": self.doc_id,
            "title": self.title,
            "section": self.section,
            "content": self.content,
            "file_path": self.file_path,
            "chunk_hash": self.chunk_hash,
            "char_count": self.char_count,
            "metadata": self.metadata
        }


@dataclass
class TechnicalDiagnosis:
    diagnosis_id: str
    client: str
    symptoms: str
    severity: str
    recommended_actions: List[str]
    citations: List[Citation]
    confidence_score: float
    grounded_summary: str
    created_at: str = field(default_factory=now_utc_iso)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "diagnosis_id": self.diagnosis_id,
            "client": self.client,
            "symptoms": self.symptoms,
            "severity": self.severity,
            "recommended_actions": self.recommended_actions,
            "citations": [c.to_dict() for c in self.citations],
            "confidence_score": round(self.confidence_score, 2),
            "grounded_summary": self.grounded_summary,
            "created_at": self.created_at
        }


@dataclass
class OnboardingCurriculum:
    employee_id: str
    role: str
    modules: List[Dict[str, Any]]
    progress_percentage: float = 0.0
    completed_checklists: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "employee_id": self.employee_id,
            "role": self.role,
            "modules": self.modules,
            "progress_percentage": round(self.progress_percentage, 1),
            "completed_checklists": self.completed_checklists
        }


@dataclass
class OperationalHandoff:
    handoff_id: str
    shift_lead: str
    target_shift: str
    active_incidents: List[Dict[str, Any]]
    resolved_incidents: List[Dict[str, Any]]
    pending_tasks: List[str]
    critical_warnings: List[str]
    audit_hash: str = ""
    created_at: str = field(default_factory=now_utc_iso)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "handoff_id": self.handoff_id,
            "shift_lead": self.shift_lead,
            "target_shift": self.target_shift,
            "active_incidents": self.active_incidents,
            "resolved_incidents": self.resolved_incidents,
            "pending_tasks": self.pending_tasks,
            "critical_warnings": self.critical_warnings,
            "audit_hash": self.audit_hash,
            "created_at": self.created_at
        }
