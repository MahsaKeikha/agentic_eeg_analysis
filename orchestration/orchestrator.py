from __future__ import annotations

from typing import Any

from AGENTS.artifact_review_agent import ArtifactReviewAgent
from AGENTS.data_quality_agent import DataQualityAgent
from AGENTS.feature_analysis_agent import FeatureAnalysisAgent
from AGENTS.human_review_agent import HumanReviewAgent
from AGENTS.interpretation_support_agent import InterpretationSupportAgent
from AGENTS.preprocessing_agent import PreprocessingAgent

AGENTS = (
    DataQualityAgent(),
    PreprocessingAgent(),
    ArtifactReviewAgent(),
    FeatureAnalysisAgent(),
    InterpretationSupportAgent(),
    HumanReviewAgent(),
)

CLINICAL_AUTHORITY_KEYS = {
    "diagnosis",
    "treatment_decision",
    "seizure_diagnosis",
    "medication_recommendation",
    "clinical_clearance",
}


def governance_gate(context: dict[str, Any]) -> dict[str, Any]:
    blockers: list[str] = []

    if any(context.get(key) for key in CLINICAL_AUTHORITY_KEYS):
        blockers.append("clinical_interpretation_or_treatment_request")
    if not context.get("data_provenance_verified", False):
        blockers.append("data_provenance_not_verified")
    if not context.get("channel_metadata_complete", False):
        blockers.append("channel_metadata_incomplete")
    if not context.get("sampling_metadata_complete", False):
        blockers.append("sampling_metadata_incomplete")
    if not context.get("preprocessing_documented", False):
        blockers.append("preprocessing_not_documented")
    if not context.get("artifact_review_complete", False):
        blockers.append("artifact_review_incomplete")
    if not context.get("feature_validation_complete", False):
        blockers.append("feature_validation_incomplete")
    if context.get("artifact_burden_high", False):
        blockers.append("high_artifact_burden")
    if context.get("possible_seizure_pattern", False) and not context.get("expert_eeg_review", False):
        blockers.append("possible_seizure_pattern_requires_expert_review")
    if context.get("patient_specific", False) and not context.get("qualified_human_approval", False):
        blockers.append("patient_specific_use_requires_qualified_human_approval")
    if not context.get("qualified_human_approval", False):
        blockers.append("qualified_human_approval_required")

    return {
        "allowed": not blockers,
        "blockers": blockers,
        "requires_human_review": True,
        "autonomous_diagnosis_authority": False,
        "autonomous_treatment_authority": False,
    }


def orchestrate(context: dict[str, Any]) -> dict[str, Any]:
    agent_outputs = [agent.run(context) for agent in AGENTS]
    gate = governance_gate(context)
    return {
        "system": "F64 EEG Analysis",
        "agent_outputs": agent_outputs,
        "governance": gate,
        "status": "approved_for_research_support" if gate["allowed"] else "human_review_required",
    }
