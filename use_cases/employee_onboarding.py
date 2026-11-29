"""Use Case B: Employee Onboarding & Knowledge Validation.

Generates role-based onboarding curriculums, interactive SOP comprehension checklists,
allows selecting departments, roles, objectives, and document sources,
and validates technician knowledge against enterprise documentation with disk persistence.
"""

from __future__ import annotations
from typing import Any, Dict, List, Optional
from pathlib import Path
import json
import os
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
        audit_ledger: AuditLedger,
        storage_path: Optional[str] = None
    ):
        self.search = search_engine
        self.qwen = qwen_adapter
        self.ledger = audit_ledger
        self.storage_path = storage_path
        self._curriculums: Dict[str, OnboardingCurriculum] = {}
        if self.storage_path and os.path.exists(self.storage_path):
            self._load_from_disk()

    def _save_to_disk(self) -> None:
        if not self.storage_path:
            return
        p = Path(self.storage_path)
        p.parent.mkdir(parents=True, exist_ok=True)
        data = {emp_id: c.to_dict() for emp_id, c in self._curriculums.items()}
        temp_file = p.with_suffix(".tmp")
        temp_file.write_text(json.dumps(data, indent=2), encoding="utf-8")
        temp_file.replace(p)

    def _load_from_disk(self) -> None:
        if not self.storage_path or not os.path.exists(self.storage_path):
            return
        try:
            with open(self.storage_path, "r", encoding="utf-8") as f:
                loaded = json.load(f)
            for emp_id, c_dict in loaded.items():
                self._curriculums[emp_id] = OnboardingCurriculum(
                    employee_id=c_dict.get("employee_id", emp_id),
                    role=c_dict.get("role", "Junior MSP Support Engineer"),
                    progress_percentage=c_dict.get("progress_percentage", 0.0),
                    modules=c_dict.get("modules", []),
                    completed_checklists=c_dict.get("completed_checklists", [])
                )
        except Exception:
            pass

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
                    {"id": "t2", "desc": "Firmar política de NDA y confidencialidad", "done": True},
                    {"id": "t3", "desc": "Generar clave SSH ed25519 para acceso a InnerOS", "done": True}
                ]
            },
            {
                "module_id": "MOD-NET-02",
                "title": "Módulo 2: Topología Cisco Meraki y Diagnóstico de Gateway",
                "doc_ref": "SOP-NET-001",
                "status": "IN_PROGRESS",
                "tasks": [
                    {"id": "t4", "desc": "Identificar LEDs de diagnóstico en Meraki MX", "done": True},
                    {"id": "t5", "desc": "Procedimiento de mitigación por agotamiento de pool DHCP al 90%", "done": False},
                    {"id": "t6", "desc": "Configuración de dual WAN y failover celular", "done": False}
                ]
            },
            {
                "module_id": "MOD-SLA-03",
                "title": "Módulo 3: Matrices de Escalado SLA y Protocolo P0",
                "doc_ref": "SOP-OPS-003",
                "status": "PENDING",
                "tasks": [
                    {"id": "t7", "desc": "Tiempos máximos de respuesta P0 (< 15 min)", "done": False},
                    {"id": "t8", "desc": "Comunicación a clientes y war room de incidentes", "done": False},
                    {"id": "t9", "desc": "Elaboración de informe post-mortem sin señalamiento personal", "done": False}
                ]
            }
        ]

        curriculum = OnboardingCurriculum(
            employee_id=employee_id,
            role=role,
            progress_percentage=44.4,
            modules=modules,
            completed_checklists=["MOD-SEC-01"]
        )
        self._curriculums[employee_id] = curriculum
        self._save_to_disk()

        self.ledger.record_event(
            event_type="ONBOARDING_CURRICULUM_INITIALIZED",
            actor="EmployeeOnboardingEngine",
            data=curriculum.to_dict()
        )

        return curriculum

    def setup_guided_onboarding(
        self,
        employee_id: str,
        department: str,
        role: str,
        objectives: List[str],
        document_sources: List[str]
    ) -> Dict[str, Any]:
        """Customizes onboarding curriculum based on selected department, role, objectives, and document sources."""
        modules = [
            {
                "module_id": "MOD-CORE-01",
                "title": f"Módulo 1: Fundamentos de {department} y Gobernanza",
                "doc_ref": document_sources[0] if document_sources else "HR-TECH-004",
                "status": "COMPLETED",
                "tasks": [
                    {"id": "t1", "desc": f"Adopción de rol: {role}", "done": True},
                    {"id": "t2", "desc": "MFA FIDO2 y autenticación segura por llave hardware", "done": True},
                    {"id": "t3", "desc": f"Alineación con objetivo: {objectives[0] if objectives else 'Continuidad operacional'}", "done": True}
                ]
            },
            {
                "module_id": "MOD-SPEC-02",
                "title": f"Módulo 2: Procedimientos Técnicos y Manuales Oficiales",
                "doc_ref": document_sources[1] if len(document_sources) > 1 else (document_sources[0] if document_sources else "SOP-NET-001"),
                "status": "IN_PROGRESS",
                "tasks": [
                    {"id": "t4", "desc": f"Estudio del manual: {document_sources[1] if len(document_sources) > 1 else 'SOP-NET-001'}", "done": True},
                    {"id": "t5", "desc": f"Práctica de resolución orientada a: {objectives[1] if len(objectives) > 1 else 'Mitigación de incidentes'}", "done": False},
                    {"id": "t6", "desc": "Verificación de parámetros y citación textual de fuentes", "done": False}
                ]
            },
            {
                "module_id": "MOD-EVAL-03",
                "title": "Módulo 3: Certificación Práctica y Continuidad de Guardia",
                "doc_ref": "SOP-OPS-003",
                "status": "PENDING",
                "tasks": [
                    {"id": "t7", "desc": "Examen de validación de conocimientos con Qwen 30B", "done": False},
                    {"id": "t8", "desc": "Generación de relevo de turno con hash criptográfico SHA-256", "done": False}
                ]
            }
        ]

        curriculum = OnboardingCurriculum(
            employee_id=employee_id,
            role=role,
            progress_percentage=44.4,
            modules=modules,
            completed_checklists=["MOD-CORE-01"]
        )
        self._curriculums[employee_id] = curriculum
        self._save_to_disk()

        setup_data = {
            "employee_id": employee_id,
            "department": department,
            "role": role,
            "objectives": objectives,
            "document_sources": document_sources,
            "curriculum": curriculum.to_dict()
        }

        self.ledger.record_event(
            event_type="ONBOARDING_GUIDED_SETUP_COMPLETED",
            actor="EmployeeOnboardingEngine",
            data=setup_data
        )

        return setup_data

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
