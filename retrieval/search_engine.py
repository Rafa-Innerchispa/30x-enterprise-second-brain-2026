"""Hybrid Search and Grounded Retrieval Engine.

Performs keyword/lexical and semantic retrieval over document chunks,
extracting exact quotes and producing verifiable citations.
"""

from __future__ import annotations
import math
import re
from typing import Any, Dict, List, Optional, Tuple

from core.models import DocumentChunk, Citation


class GroundedSearchEngine:
    def __init__(self, chunks: Optional[List[DocumentChunk]] = None):
        self.chunks: List[DocumentChunk] = chunks or []
        self._index_terms: Dict[str, List[int]] = {}
        self._build_inverted_index()

    def add_chunks(self, new_chunks: List[DocumentChunk]) -> None:
        self.chunks.extend(new_chunks)
        self._build_inverted_index()

    def _tokenize(self, text: str) -> List[str]:
        return [w.lower() for w in re.findall(r"\b\w{3,}\b", text)]

    def _build_inverted_index(self) -> None:
        self._index_terms.clear()
        for idx, chunk in enumerate(self.chunks):
            tokens = set(self._tokenize(chunk.title + " " + chunk.section + " " + chunk.content))
            for t in tokens:
                self._index_terms.setdefault(t, []).append(idx)

    def search(self, query: str, top_k: int = 3) -> List[Tuple[DocumentChunk, Citation]]:
        """Searches indexed chunks and generates grounded citations."""
        query_tokens = self._tokenize(query)
        if not query_tokens:
            return []

        scores: Dict[int, float] = {}
        num_docs = max(1, len(self.chunks))

        for t in query_tokens:
            matching_indices = self._index_terms.get(t, [])
            # Inverse document frequency
            idf = math.log((num_docs + 1) / (len(matching_indices) + 1)) + 1.0

            for doc_idx in matching_indices:
                chunk = self.chunks[doc_idx]
                content_lower = chunk.content.lower()
                tf = content_lower.count(t)
                # Boost if in title or section
                title_boost = 2.0 if t in chunk.title.lower() else 1.0
                section_boost = 1.5 if t in chunk.section.lower() else 1.0
                
                scores[doc_idx] = scores.get(doc_idx, 0.0) + (tf * idf * title_boost * section_boost)

        sorted_indices = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_k]
        results: List[Tuple[DocumentChunk, Citation]] = []

        for idx, raw_score in sorted_indices:
            chunk = self.chunks[idx]
            norm_score = min(1.0, raw_score / 15.0)

            # Extract the most relevant quote sentence
            quote = self._extract_best_quote(chunk.content, query_tokens)

            citation = Citation(
                file_path=chunk.file_path,
                section=chunk.section,
                doc_id=chunk.doc_id,
                chunk_hash=chunk.chunk_hash,
                quote=quote,
                relevance_score=norm_score
            )
            results.append((chunk, citation))

        return results

    def _extract_best_quote(self, content: str, query_tokens: List[str]) -> str:
        """Finds the sentence with the highest concentration of query tokens."""
        sentences = re.split(r"(?<=[.!?\n])\s+", content)
        best_sentence = sentences[0] if sentences else content[:120]
        max_overlap = -1

        for s in sentences:
            s_clean = s.strip()
            if len(s_clean) < 15:
                continue
            s_tokens = set(self._tokenize(s_clean))
            overlap = len(s_tokens.intersection(query_tokens))
            if overlap > max_overlap:
                max_overlap = overlap
                best_sentence = s_clean

        return best_sentence[:220].strip()
