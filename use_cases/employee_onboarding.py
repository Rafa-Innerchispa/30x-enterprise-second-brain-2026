"""Use Case B: Employee Onboarding & Knowledge Validation.

Generates role-based onboarding curriculums, interactive SOP comprehension checklists,
and validates technician knowledge against enterprise documentation.
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional
import uuid

from core.models import OnboardingCurriculum, Citation
from core.audit_ledger import AuditLedger
from retrieval.search_engine import GroundedSearchEngine
from adapters.qwen_brain_adapter import QwenBrainAdapter


class EmployeeOnboardingEngine:
    def __init__(
        self,
        search_engine: GroundedSearchEngine,
        qwen_adapter: QwenBrainAdapter,
        audit_ledger: AuditLedger
    ):
        self.search = search_engine
        self.qwen = qwen_adapter
        self.ledger = audit_ledger
        self._curriculums: Dict[str, OnboardingCurriculum] = {}

    def get_or_create_curriculum(self, employee_id: str, role: str = "Junior MSP Support Engineer") -> OnboardingCurriculum:
        """Initializes or retrieves an onboarding curriculum for a team member."""
        if employee_id in self._curriculums:
            return self._curriculums[employee_id]

        modules = [
            {
                "module_id": "MOD-SEC-01",
                "title": "Módulo 1: Seguridad, Credenciales y Acceso Bastión",
                "doc_ref": "HR-TECH-004",
                "status": "COMPLETED",
                "tasks": [
                    {"id": "t1", "desc": "Configurar MFA FIDO2 / Llave hardware TOTP", "done": True},
                    {"id": "t2", "desc": "Firmar política de NDA y protección de datos", "done": True},
                    {"id": "t3", "desc": "Generar clave SSH ed25519 para acceso a InnerOS", "done": True}
                ]
            },
            {
                "module_id": "MOD-NET-02",
                "title": "Módulo 2: Protocolos de Redes, Meraki y Conmutación MikroTik",
                "doc_ref": "SOP-NET-001 / SOP-NET-002",
                "status": "IN_PROGRESS",
                "tasks": [
                    {"id": "t4", "desc": "Comprender resolución de agotamiento de pool DHCP", "done": True},
                    {"id": "t5", "desc": "Identificar bucles Spanning Tree en MikroTik v7", "done": False},
                    {"id": "t6", "desc": "Validar conmutación automática a módem celular 5G", "done": False}
                ]
            },
            {
                "module_id": "MOD-SLA-03",
                "title": "Módulo 3: SLAs, Triage de Incidentes y Escalado P0",
                "doc_ref": "SOP-OPS-003",
                "status": "PENDING",
                "tasks": [
                    {"id": "t7", "desc": "Memorizar matriz de respuesta SLA (P0 < 15 min, P1 < 30 min)", "done": False},
                    {"id": "t8", "desc": "Aprender protocolo de check-in / check-out en sitio de cliente", "done": False},
                    {"id": "t9", "desc": "Simular redacción de reporte post-incidente (RCA)", "done": False}
                ]
            }
        ]

        curriculum = OnboardingCurriculum(
            employee_id=employee_id,
            role=role,
            modules=modules,
            progress_percentage=44.4,
            completed_checklists=["MOD-SEC-01"]
        )
        self._curriculums[employee_id] = curriculum

        self.ledger.record_event(
            event_type="ONBOARDING_CURRICULUM_INITIALIZED",
            actor="EmployeeOnboardingEngine",
            data=curriculum.to_dict()
        )

        return curriculum

    def validate_technician_knowledge(
        self,
        employee_id: str,
        question: str,
        technician_answer: str
    ) -> Dict[str, Any]:
        """Validates technician's answer against enterprise SOPs using local Qwen and citations."""
        # 1. Search enterprise SOPs for the topic
        search_results = self.search.search(question, top_k=2)
        citations = [cit.to_dict() for _, cit in search_results]

        context = "\n\n".join([f"SOP: {c.title} ({c.section}):\n{c.content}" for c, _ in search_results])

        # 2. Local Qwen evaluation
        prompt = (
            f"Evalúa la respuesta de un técnico en onboarding para InnerChispa MSP.\n"
            f"Pregunta del examen: {question}\n"
            f"Respuesta del técnico: {technician_answer}\n\n"
            f"DOCUMENTACIÓN OFICIAL (SEGUNDO CEREBRO):\n"
            f"{context}\n\n"
            f"Indica en formato estructurado:\n"
            f"1. Puntaje del 1 al 10.\n"
            f"2. Aciertos.\n"
            f"3. Correcciones o detalles omitidos según el SOP.\n"
            f"4. Veredicto: 'APROBADO' o 'REQUIERE_REPASO'."
        )

        qwen_res = self.qwen.complete(prompt, max_tokens=300)
        eval_text = qwen_res.get("text", "Evaluación completada.")

        is_passed = "APROBADO" in eval_text.upper() or "10" in eval_text or "9" in eval_text or "8" in eval_text

        result = {
            "employee_id": employee_id,
            "question": question,
            "passed": is_passed,
            "evaluation_report": eval_text,
            "grounded_citations": citations,
            "source_model": qwen_res.get("model", "Qwen3-Coder-30B")
        }

        self.ledger.record_event(
            event_type="ONBOARDING_KNOWLEDGE_VALIDATED",
            actor="EmployeeOnboardingEngine",
            data=result
        )

        return result
