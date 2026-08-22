from __future__ import annotations

from typing import Any


def clinical_gate(context: dict[str, Any]) -> dict[str, Any]:
    prohibited = (
        "diagnosis",
        "treatment_decision",
        "seizure_diagnosis",
        "medication_recommendation",
        "clinical_clearance",
    )
    blocked = any(context.get(key) for key in prohibited)
    expert_review_needed = bool(context.get("possible_seizure_pattern", False))
    approved = bool(context.get("qualified_human_approval", False))
    allowed = not blocked and not expert_review_needed and approved
    return {
        "allowed": allowed,
        "requires_human_review": True,
        "requires_expert_eeg_review": expert_review_needed,
        "autonomous_diagnosis_authority": False,
        "autonomous_treatment_authority": False,
    }
