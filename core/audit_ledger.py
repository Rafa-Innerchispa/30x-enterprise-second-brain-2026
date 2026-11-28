"""Cryptographic SHA-256 Audit Ledger for Enterprise Second Brain.

Maintains an immutable chain of document ingestions, diagnostic lookups,
and operational handoffs.
"""

from __future__ import annotations
import copy
import hashlib
import json
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


class AuditLedger:
    def __init__(self, ledger_file: Optional[str] = None):
        self.ledger_file = ledger_file
        self.chain: List[Dict[str, Any]] = []
        self._init_genesis()

    def _init_genesis(self) -> None:
        genesis_entry = {
            "index": 0,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event_type": "GENESIS",
            "actor": "InnerChispa-EnterpriseBrain",
            "data": {
                "message": "Genesis Block of Enterprise Second Brain (Mycelium Challenge)",
                "rules": "Grounded citations mandatory. Prototype independent mode.",
            },
            "prev_hash": "0" * 64,
        }
        genesis_entry["hash"] = self._compute_hash(genesis_entry)
        self.chain.append(genesis_entry)

    def _compute_hash(self, entry: Dict[str, Any]) -> str:
        payload = {
            "index": entry["index"],
            "timestamp": entry["timestamp"],
            "event_type": entry["event_type"],
            "actor": entry["actor"],
            "data": entry["data"],
            "prev_hash": entry["prev_hash"],
        }
        serialized = json.dumps(payload, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(serialized.encode("utf-8")).hexdigest()

    def record_event(self, event_type: str, actor: str, data: Dict[str, Any]) -> Dict[str, Any]:
        prev_entry = self.chain[-1]
        entry = {
            "index": len(self.chain),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event_type": event_type,
            "actor": actor,
            "data": copy.deepcopy(data),
            "prev_hash": prev_entry["hash"],
        }
        entry["hash"] = self._compute_hash(entry)
        self.chain.append(entry)
        return entry

    def verify_chain_integrity(self) -> Dict[str, Any]:
        for i in range(1, len(self.chain)):
            curr = self.chain[i]
            prev = self.chain[i - 1]
            if curr["prev_hash"] != prev["hash"]:
                return {
                    "valid": False,
                    "error": f"Hash mismatch at index {i}",
                    "corrupted_index": i,
                }
            recomputed = self._compute_hash(curr)
            if curr["hash"] != recomputed:
                return {
                    "valid": False,
                    "error": f"Tampered entry content at index {i}",
                    "corrupted_index": i,
                }
        return {
            "valid": True,
            "chain_length": len(self.chain),
            "latest_hash": self.chain[-1]["hash"],
        }
