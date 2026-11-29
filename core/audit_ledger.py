"""Cryptographic SHA-256 Audit Ledger for Enterprise Second Brain.

Maintains an immutable chain of document ingestions, diagnostic lookups,
and operational handoffs with disk persistence across session restarts.
"""

from __future__ import annotations
import copy
import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class AuditLedger:
    def __init__(self, ledger_file: Optional[str] = None):
        self.ledger_file = ledger_file
        self.chain: List[Dict[str, Any]] = []
        if self.ledger_file and os.path.exists(self.ledger_file):
            self._load_from_disk()
        else:
            self._init_genesis()
            if self.ledger_file:
                self._save_to_disk()

    def _init_genesis(self) -> None:
        genesis_entry = {
            "index": 0,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event_type": "GENESIS",
            "actor": "InnerChispa-EnterpriseBrain",
            "data": {
                "message": "Genesis Block of Enterprise Second Brain",
                "rules": "Grounded citations mandatory. Prototype independent mode. SHA-256 verifiable traceability.",
            },
            "prev_hash": "0" * 64,
        }
        genesis_entry["hash"] = self._compute_hash(genesis_entry)
        self.chain = [genesis_entry]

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

    def _save_to_disk(self) -> None:
        if not self.ledger_file:
            return
        p = Path(self.ledger_file)
        p.parent.mkdir(parents=True, exist_ok=True)
        temp_file = p.with_suffix(".tmp")
        temp_file.write_text(json.dumps(self.chain, indent=2), encoding="utf-8")
        temp_file.replace(p)

    def _load_from_disk(self) -> None:
        if not self.ledger_file or not os.path.exists(self.ledger_file):
            return
        try:
            with open(self.ledger_file, "r", encoding="utf-8") as f:
                loaded = json.load(f)
            if isinstance(loaded, list) and len(loaded) > 0:
                self.chain = loaded
            else:
                self._init_genesis()
                self._save_to_disk()
        except Exception:
            self._init_genesis()
            self._save_to_disk()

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
        self._save_to_disk()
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
