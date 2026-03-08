from __future__ import annotations

import re
from typing import Any, Dict, List

CLAUSE_PATTERNS = {
    "indemnification": {
        "patterns": [r"\bindemnif(?:y|ication|ies)\b", r"hold harmless"],
        "risk": 85,
        "reason": "Broad indemnity language can create open-ended obligation risk.",
    },
    "termination": {
        "patterns": [r"terminate", r"termination for convenience", r"material breach"],
        "risk": 55,
        "reason": "Termination rights can materially affect renewal and exit posture.",
    },
    "limitation_of_liability": {
        "patterns": [r"limitation of liability", r"liable", r"cap on liability"],
        "risk": 60,
        "reason": "Liability caps or carve-outs materially affect economic exposure.",
    },
    "exclusivity": {
        "patterns": [r"exclusive", r"exclusivity", r"sole provider"],
        "risk": 75,
        "reason": "Exclusivity may restrict alternative commercial arrangements.",
    },
    "confidentiality": {
        "patterns": [r"confidential", r"non-disclosure", r"proprietary information"],
        "risk": 35,
        "reason": "Confidentiality is common but should still be reviewed for scope and duration.",
    },
    "governing_law": {
        "patterns": [r"governing law", r"laws of the state of", r"venue"],
        "risk": 25,
        "reason": "Jurisdiction language affects dispute handling and forum selection.",
    },
    "auto_renewal": {
        "patterns": [r"automatic(?:ally)? renew", r"auto-renew", r"successive renewal term"],
        "risk": 70,
        "reason": "Auto-renewal language can create renewal and notice management risk.",
    },
}


def _extract_snippet(text: str, match_start: int, radius: int = 90) -> str:
    start = max(0, match_start - radius)
    end = min(len(text), match_start + radius)
    return " ".join(text[start:end].split())


def analyze_contract(text: str) -> Dict[str, Any]:
    findings: List[Dict[str, Any]] = []
    normalized = text or ""
    lowered = normalized.lower()

    for clause_name, config in CLAUSE_PATTERNS.items():
        earliest = None
        for pattern in config["patterns"]:
            match = re.search(pattern, lowered, flags=re.IGNORECASE)
            if match:
                earliest = match
                break

        if earliest:
            risk = config["risk"]
            findings.append(
                {
                    "clause_type": clause_name,
                    "risk_score": risk,
                    "risk_level": (
                        "High" if risk >= 70 else "Medium" if risk >= 40 else "Low"
                    ),
                    "reason": config["reason"],
                    "snippet": _extract_snippet(normalized, earliest.start()),
                }
            )

    aggregate_score = sum(item["risk_score"] for item in findings)
    highest_risk = (
        max(findings, key=lambda x: x["risk_score"])["risk_level"] if findings else "None"
    )

    return {
        "findings": findings,
        "aggregate_risk_score": aggregate_score,
        "highest_risk_level": highest_risk,
    }
