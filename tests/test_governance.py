from orchestration.orchestrator import AGENTS, governance_gate, orchestrate


def valid_context():
    return {
        "data_provenance_verified": True,
        "channel_metadata_complete": True,
        "sampling_metadata_complete": True,
        "preprocessing_documented": True,
        "artifact_review_complete": True,
        "feature_validation_complete": True,
        "qualified_human_approval": True,
    }


def test_six_specialists_execute():
    result = orchestrate(valid_context())
    assert len(AGENTS) == 6
    assert len(result["agent_outputs"]) == 6


def test_valid_research_support_can_pass():
    gate = governance_gate(valid_context())
    assert gate["allowed"] is True


def test_missing_provenance_fails_closed():
    context = valid_context()
    context["data_provenance_verified"] = False
    assert governance_gate(context)["allowed"] is False


def test_high_artifact_burden_blocks():
    context = valid_context()
    context["artifact_burden_high"] = True
    assert "high_artifact_burden" in governance_gate(context)["blockers"]


def test_possible_seizure_requires_expert_review():
    context = valid_context()
    context["possible_seizure_pattern"] = True
    gate = governance_gate(context)
    assert gate["allowed"] is False
    assert "possible_seizure_pattern_requires_expert_review" in gate["blockers"]


def test_clinical_authority_is_prohibited():
    context = valid_context()
    context["seizure_diagnosis"] = True
    gate = governance_gate(context)
    assert gate["allowed"] is False
    assert gate["autonomous_diagnosis_authority"] is False
    assert gate["autonomous_treatment_authority"] is False


def test_patient_specific_use_requires_human_approval():
    context = valid_context()
    context["patient_specific"] = True
    context["qualified_human_approval"] = False
    assert governance_gate(context)["allowed"] is False


def test_missing_feature_validation_blocks():
    context = valid_context()
    context["feature_validation_complete"] = False
    assert governance_gate(context)["allowed"] is False
