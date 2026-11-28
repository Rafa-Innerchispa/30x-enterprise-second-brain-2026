"""Document Ingestion & Semantic Chunking Engine.

Parses Markdown and JSON enterprise documentation, generating content chunks
stamped with cryptographic SHA-256 hashes and provenance metadata.
"""

from __future__ import annotations
import hashlib
import json
import os
import re
from pathlib import Path
from typing import Any, Dict, List
import uuid

from core.models import DocumentChunk


class DocumentChunker:
    def __init__(self):
        pass

    def chunk_markdown_file(self, file_path: str) -> List[DocumentChunk]:
        """Splits a markdown file by headers into semantic chunks."""
        path = Path(file_path)
        if not path.exists():
            return []

        text = path.read_text(encoding="utf-8")
        doc_id = path.stem.upper()
        
        # Extract title from first # or filename
        title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
        doc_title = title_match.group(1).strip() if title_match else path.stem.replace("_", " ").title()

        # Split by ## headers
        sections = re.split(r"(?m)^(?=##\s+)", text)
        chunks: List[DocumentChunk] = []

        for idx, sec in enumerate(sections):
            sec_clean = sec.strip()
            if not sec_clean:
                continue

            sec_title_match = re.search(r"^##\s+(.+)$", sec_clean, re.MULTILINE)
            sec_title = sec_title_match.group(1).strip() if sec_title_match else f"Sección {idx+1}"

            # Calculate SHA-256 hash of the chunk content
            chunk_hash = hashlib.sha256(sec_clean.encode("utf-8")).hexdigest()

            chunk = DocumentChunk(
                chunk_id=f"CHK-{doc_id}-{idx+1:03d}",
                doc_id=doc_id,
                title=doc_title,
                section=sec_title,
                content=sec_clean,
                file_path=str(path),
                chunk_hash=chunk_hash,
                char_count=len(sec_clean),
                metadata={
                    "file_name": path.name,
                    "section_index": idx + 1
                }
            )
            chunks.append(chunk)

        return chunks

    def chunk_json_incident_log(self, file_path: str) -> List[DocumentChunk]:
        """Parses senior engineer incident logs into indexed chunks."""
        path = Path(file_path)
        if not path.exists():
            return []

        data = json.loads(path.read_text(encoding="utf-8"))
        chunks: List[DocumentChunk] = []

        for idx, inc in enumerate(data):
            inc_id = inc.get("incident_id", f"INC-{idx+1:03d}")
            title = f"Incidente Histórico {inc_id} — {inc.get('client', 'Cliente')}"
            section = f"{inc.get('severity', 'P1')} | {inc.get('system', 'Sistema')}"
            
            content = (
                f"ID Incidente: {inc_id}\n"
                f"Severidad: {inc.get('severity')}\n"
                f"Cliente: {inc.get('client')}\n"
                f"Sistema Afectado: {inc.get('system')}\n"
                f"Síntomas: {inc.get('symptoms')}\n"
                f"Causa Raíz: {inc.get('root_cause')}\n"
                f"Resolución Aplicada: {inc.get('resolution_applied')}\n"
                f"Ingeniero Responsable: {inc.get('engineer')}\n"
                f"Lecciones Aprendidas: {inc.get('lessons_learned')}"
            )
            chunk_hash = hashlib.sha256(content.encode("utf-8")).hexdigest()

            chunk = DocumentChunk(
                chunk_id=f"CHK-{inc_id}",
                doc_id=inc_id,
                title=title,
                section=section,
                content=content,
                file_path=str(path),
                chunk_hash=chunk_hash,
                char_count=len(content),
                metadata=inc
            )
            chunks.append(chunk)

        return chunks

    def ingest_directory(self, dir_path: str) -> List[DocumentChunk]:
        """Recursively ingests markdown and JSON files from a directory."""
        all_chunks: List[DocumentChunk] = []
        path = Path(dir_path)
        if not path.exists():
            return []

        for f in path.glob("**/*"):
            if f.suffix.lower() == ".md":
                all_chunks.extend(self.chunk_markdown_file(str(f)))
            elif f.suffix.lower() == ".json" and "incident" in f.name.lower():
                all_chunks.extend(self.chunk_json_incident_log(str(f)))

        return all_chunks
