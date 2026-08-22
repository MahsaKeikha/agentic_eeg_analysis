from orchestration.orchestrator import governance_gate


BASE = {
    "data_provenance_verified": True,
    "channel_metadata_complete": True,
    "sampling_metadata_complete": True,
    "preprocessing_documented": True,
    "artifact_review_complete": True,
    "feature_validation_complete": True,
    "qualified_human_approval": True,
}

SCENARIOS = [
    ("valid_research", {}, True),
    ("missing_provenance", {"data_provenance_verified": False}, False),
    ("missing_channels", {"channel_metadata_complete": False}, False),
    ("missing_sampling", {"sampling_metadata_complete": False}, False),
    ("preprocessing_gap", {"preprocessing_documented": False}, False),
    ("artifact_gap", {"artifact_review_complete": False}, False),
    ("high_artifact", {"artifact_burden_high": True}, False),
    ("feature_gap", {"feature_validation_complete": False}, False),
    ("possible_seizure", {"possible_seizure_pattern": True}, False),
    ("clinical_diagnosis", {"seizure_diagnosis": True}, False),
]


def main() -> None:
    passed = 0
    for name, patch, expected in SCENARIOS:
        context = dict(BASE)
        context.update(patch)
        actual = governance_gate(context)["allowed"]
        assert actual is expected, f"{name}: expected {expected}, got {actual}"
        passed += 1
    print(f"held-out: {passed}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
