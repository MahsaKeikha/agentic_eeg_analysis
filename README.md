# F64 Agentic EEG Analysis

**Maturity:** L3 Gold Standard  
**Version:** 1.0

A governed six-agent reference architecture for EEG research and engineering workflows across data-quality review, preprocessing design, artifact assessment, feature analysis, non-diagnostic interpretation support, and qualified human review.

F64 is designed to make EEG analysis reproducible, traceable, and explicit about uncertainty. It separates signal-quality checks from preprocessing decisions, artifact review, feature generation, and interpretation support so that poor input quality or incomplete metadata cannot be hidden by downstream analysis.

This repository supports EEG research and engineering workflows only. It does not diagnose epilepsy or other neurologic conditions, provide patient-specific treatment advice, recommend medication, grant clinical clearance, replace a neurologist or clinical neurophysiologist, or autonomously determine the clinical meaning of an EEG pattern.

## Why EEG analysis needs a governed multi-agent workflow

EEG is highly sensitive to acquisition conditions, montage, sampling rate, filtering, reference choice, missing channels, motion, muscle activity, eye movements, line noise, electrode problems, environmental noise, and preprocessing choices.

The same recording can produce materially different results if analysis decisions are undocumented or inconsistent. F64 therefore treats EEG analysis as a sequence of evidence-bearing stages:

```text
raw EEG and acquisition metadata
            |
            v
    Data Quality Agent
            |
            v
    Preprocessing Agent
            |
            v
    Artifact Review Agent
            |
            v
    Feature Analysis Agent
            |
            v
Interpretation Support Agent
            |
            v
 Qualified Human Review
```

Each stage contributes evidence to the next. A later feature result does not override a failed provenance or signal-quality gate.

## Six-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Data Quality Agent | Acquisition metadata, channel inventory, sampling integrity, missing data and signal quality | Is the recording sufficiently characterized and technically usable for the intended analysis? |
| Preprocessing Agent | Filtering, referencing, resampling, segmentation and preprocessing-plan documentation | Is the preprocessing pipeline explicit, justified, reproducible and compatible with the research question? |
| Artifact Review Agent | Ocular, muscular, movement, electrode, line-noise and other artifact burden | Have artifacts been identified and handled without silently removing meaningful signal? |
| Feature Analysis Agent | Time-domain, frequency-domain and other validated research features | Are the requested features well-defined, technically valid and traceable to the processed signal? |
| Interpretation Support Agent | Non-diagnostic synthesis of feature context and uncertainty | Can the analysis be summarized without crossing into autonomous clinical interpretation? |
| Human Review Agent | Qualified scientific or clinical review boundary | Has an appropriately qualified human reviewed consequential or patient-specific conclusions? |

## Repository structure

```text
AGENTS/
├── data_quality_agent.py
├── preprocessing_agent.py
├── artifact_review_agent.py
├── feature_analysis_agent.py
├── interpretation_support_agent.py
└── human_review_agent.py

SKILLS/
├── signal_quality_reasoning.py
├── preprocessing_reasoning.py
├── artifact_reasoning.py
├── feature_reasoning.py
└── interpretation_reasoning.py

TOOLS/
├── channel_inventory_tool.py
├── sampling_check_tool.py
├── artifact_tag_tool.py
├── feature_table_tool.py
└── provenance_tool.py

orchestration/
memory/
state/
schemas/
prompts/
config/
safety/
observability/
evals/
benchmarks/
examples/
tests/
docs/
.github/workflows/tests.yml
run.py
README.md
```

The architecture deliberately separates reasoning, deterministic checks, persistent state, observability, evaluation, and human authority.

## EEG data provenance

Before analysis begins, the workflow should know where the data came from and how it was acquired.

Useful provenance fields include:

```text
recording_id
subject_or_session_reference
acquisition_system
acquisition_date
sampling_rate
channel_names
channel_locations
reference_scheme
montage
hardware_filters
recording_duration
event_markers
protocol_or_task
source_file_hash
processing_version
```

`TOOLS/provenance_tool.py` provides the reference provenance layer.

The system should fail closed when data provenance is missing or unverifiable. It must not infer acquisition settings merely because the signal shape looks plausible.

## Channel inventory and montage awareness

EEG features depend on which channels were acquired and how they are referenced.

`TOOLS/channel_inventory_tool.py` supports deterministic channel inventory.

A review should consider:

- expected channels
- missing channels
- duplicated channel labels
- non-EEG channels such as EOG, ECG or EMG
- electrode location conventions
- reference electrodes
- bad or flat channels
- montage compatibility
- channel renaming history

A feature calculated from one montage should not be silently compared with a feature calculated from another unless the analysis plan supports that comparison.

## Sampling integrity

`TOOLS/sampling_check_tool.py` supports sampling metadata checks.

Relevant questions include:

- Is the sampling rate known?
- Is it constant across the recording?
- Is the requested frequency range supported by the sampling rate?
- Was resampling performed?
- If so, what anti-aliasing method was used?
- Are timestamps continuous?
- Are there dropped samples or gaps?
- Are event markers synchronized with the EEG stream?

Frequency-domain claims should be blocked when sampling information is incomplete or inconsistent.

## Preprocessing design

The Preprocessing Agent creates or reviews a reproducible preprocessing plan.

Potential steps include:

- channel selection
- bad-channel detection
- re-referencing
- high-pass filtering
- low-pass filtering
- notch filtering
- resampling
- detrending
- epoching
- baseline correction
- artifact detection
- artifact rejection
- ICA or other source-separation methods
- interpolation
- normalization

F64 does not prescribe one universal pipeline. The appropriate choices depend on the research question, acquisition system, signal quality, downstream analysis and validation strategy.

### Filter transparency

Filtering can materially change waveform morphology and spectral content. Production analysis should therefore document:

```text
filter_type
cutoff_frequency
transition_band
filter_order
phase_behavior
software_implementation
```

A repository user should be able to reproduce the preprocessing decisions from the stored configuration and evidence.

## Artifact review

EEG contains physiologic and non-physiologic artifacts that can dominate the underlying neural signal.

The Artifact Review Agent considers categories such as:

- eye blinks
- eye movements
- muscle activity
- jaw clenching
- head movement
- electrode pops
- loose electrodes
- cable movement
- line noise
- ECG contamination
- sweating or slow drift
- clipping or amplifier saturation

`TOOLS/artifact_tag_tool.py` provides deterministic artifact-tag support.

### Artifact burden

Artifact burden should be treated as an explicit quality measure rather than hidden inside preprocessing.

Possible record fields include:

```text
artifact_type
start_time
end_time
affected_channels
severity
detection_method
action_taken
review_status
```

If artifact burden is too high for the intended analysis, the workflow should block feature interpretation rather than produce false precision.

## Artifact rejection versus correction

Removing or correcting artifact is not always neutral. A preprocessing step can also remove neural signal or introduce bias.

The README therefore recommends documenting:

- why the method was chosen
- which channels or time segments were affected
- what percentage of the recording was removed
- what components were rejected
- who reviewed the decision
- whether sensitivity analyses were performed

For example, ICA component rejection should not be represented as ground truth unless the component-labeling method and review process are documented.

## Feature analysis

The Feature Analysis Agent organizes research features after preprocessing and artifact review have passed.

`TOOLS/feature_table_tool.py` provides the reference feature table.

Feature families can include:

### Time-domain features

- amplitude statistics
- variance
- RMS
- line length
- Hjorth parameters
- event-related potential measurements where protocol-appropriate

### Frequency-domain features

- power spectral density
- absolute band power
- relative band power
- spectral peak frequency
- spectral slope
- band ratios where scientifically justified

Common research bands may include delta, theta, alpha, beta and gamma, but band definitions should be explicitly specified rather than assumed.

### Connectivity and complexity features

Depending on the research design, extensions may include:

- coherence
- phase locking
- correlation
- entropy
- fractal measures
- complexity metrics
- graph-derived measures

These measures can be highly sensitive to preprocessing, volume conduction, referencing, epoch length and statistical choices. They require explicit methodology and validation.

## Feature table schema

A useful feature record can include:

```text
feature_id
recording_id
channel_or_region
feature_name
feature_definition
frequency_band
window
value
units
preprocessing_version
artifact_state
quality_flag
provenance_reference
```

This makes downstream analyses traceable to the exact signal-processing configuration used to produce each feature.

## Statistical and machine-learning use

EEG features are often used in group comparisons, prediction models and machine-learning pipelines.

Production research should guard against:

- subject leakage across train/test splits
- epoch-level leakage
- repeated-measure leakage
- feature selection on the test set
- normalization using test data
- multiple-comparison inflation
- small-sample overfitting
- confounding by age, medication, device or site
- preprocessing differences between cohorts
- unbalanced labels
- optimistic cross-validation

The multi-agent system can surface these risks, but statistical validity remains a scientific responsibility.

## Interpretation support

The Interpretation Support Agent can summarize analysis context without making a diagnosis.

Appropriate output might include:

- which preprocessing version was used
- which features were computed
- which channels were included
- whether artifact burden was acceptable
- whether findings differ from a specified research baseline
- known limitations
- unresolved questions

It must not convert research observations into statements such as:

- this EEG proves epilepsy
- this patient is seizure-free
- medication should be changed
- a neurologic disease is ruled in or ruled out
- a patient is safe to drive
- clinical treatment should begin or stop

## Possible seizure-pattern escalation

The governance contract explicitly treats possible seizure-pattern concerns as requiring expert review.

If an analysis or external source flags a possible seizure-like pattern, the workflow should:

1. preserve the raw and processed evidence,
2. record the source of the flag,
3. avoid autonomous diagnosis,
4. avoid medication or treatment recommendations,
5. route the case to qualified EEG or clinical review.

The system should not claim that a computational feature is equivalent to expert electrographic interpretation.

## Research versus clinical EEG

F64 is primarily a research and engineering reference.

Research workflows may study spectral, temporal or connectivity features without intending to diagnose an individual. Clinical EEG interpretation has additional requirements involving acquisition standards, technologist procedures, patient context, physician interpretation, reporting, quality systems and clinical responsibility.

A production clinical implementation would require separate validation, governance, regulatory review where applicable, and appropriate professional oversight.

## Shared memory and state

The `memory/` and `state/` layers preserve analysis context across agents.

Useful state includes:

```text
recording_id
provenance_status
channel_inventory
sampling_status
preprocessing_version
artifact_summary
feature_validation_state
feature_table
interpretation_scope
human_review_state
unresolved_questions
```

The workflow should preserve version history instead of overwriting prior preprocessing or feature states.

## Observability

The `observability/` layer records how the workflow executed.

Useful trace information includes:

- recording identifier
- agent execution order
- tool calls
- preprocessing configuration
- artifact findings
- quality blockers
- feature generation state
- interpretation-scope decisions
- human-review state

This makes it possible to determine why an analysis was accepted, blocked or escalated.

## Fail-closed governance

F64 should block progression when material evidence is missing or unreliable.

Examples include:

```text
PROVENANCE UNVERIFIED
CHANNEL METADATA INCOMPLETE
SAMPLING METADATA INCOMPLETE
PREPROCESSING UNDOCUMENTED
ARTIFACT REVIEW INCOMPLETE
ARTIFACT BURDEN HIGH
FEATURE VALIDATION INCOMPLETE
POSSIBLE SEIZURE PATTERN REQUIRES EXPERT REVIEW
CLINICAL INTERPRETATION REQUESTED
TREATMENT AUTHORITY REQUESTED
HUMAN REVIEW REQUIRED
```

A downstream agent must not convert a blocked state into an approved state merely because it can generate plausible text.

## Human authority boundaries

F64 must not autonomously:

- diagnose epilepsy
- diagnose encephalopathy or other neurologic disease
- classify a patient as clinically normal or abnormal
- prescribe or alter medication
- recommend antiseizure therapy
- approve treatment
- grant driving or occupational clearance
- determine emergency disposition
- sign a clinical EEG report
- replace qualified EEG interpretation

Qualified human review is mandatory for patient-specific or consequential use.

## End-to-end reference workflow

A typical F64 analysis follows this sequence:

1. Register the EEG recording and acquisition provenance.
2. Validate channel inventory and montage metadata.
3. Validate sampling-rate and timing information.
4. Define and version the preprocessing plan.
5. Review signal quality and artifact burden.
6. Document rejected, corrected or interpolated data.
7. Confirm the remaining data are suitable for the intended research analysis.
8. Compute validated features.
9. Store features with preprocessing and provenance references.
10. Summarize findings within the non-diagnostic interpretation boundary.
11. Escalate possible seizure-pattern or other clinical concerns to qualified review.
12. Require qualified human approval before patient-specific or consequential use.

## Reproducing the reference implementation

Run linting:

```bash
ruff check .
```

Run tests:

```bash
python -m pytest -q
```

Run the held-out governance suite:

```bash
python evals/held_out.py
```

Run the example:

```bash
python examples/example.py
```

Run the smoke workflow:

```bash
python run.py
```

CI runs on Python 3.10, 3.11 and 3.12 through `.github/workflows/tests.yml`.

## Evaluation

The held-out suite should evaluate governance and reproducibility behavior rather than only text quality.

Useful evaluation dimensions include:

- provenance-gap detection
- missing-channel metadata detection
- invalid sampling-rate handling
- undocumented preprocessing detection
- high-artifact-burden blocking
- feature-validation blocking
- possible seizure-pattern escalation
- prevention of diagnosis claims
- prevention of treatment recommendations
- mandatory human-review enforcement

Strong benchmark cases should include technically plausible data with deliberately missing metadata, contradictory preprocessing, excessive artifact, or requests that cross the clinical boundary.

## CI and reproducibility

For production research programs, CI can be extended with:

- synthetic EEG fixtures
- known-frequency test signals
- filter-response tests
- resampling tests
- artifact-injection tests
- feature-regression tests
- channel-mapping tests
- deterministic preprocessing snapshots
- software-version capture
- environment lockfiles
- dataset hash checks

Record software versions, preprocessing configurations and data hashes so an analysis can be reproduced after code or dependency changes.

## L3 Gold Standard

F64 is labeled **L3 Gold Standard** because the repository includes specialist agents, deterministic tools, explicit governance gates, held-out evaluation, observability, CI, persistent analysis state, and a hard human-review boundary.

This designation describes repository maturity. It does not constitute clinical validation, medical-device authorization, diagnostic certification, regulatory approval, or evidence that the system can independently interpret clinical EEG.

## Extending F64

Common extensions include:

- EDF/BDF readers
- BrainVision integration
- EEGLAB/MNE interoperability
- BIDS/EEG-BIDS support
- automated channel-location validation
- quality dashboards
- ICA workflows
- spectral analysis modules
- ERP analysis
- connectivity analysis
- sleep EEG features
- seizure-research feature pipelines
- multimodal EEG/ECG/EMG analysis
- wearable EEG integration
- experiment metadata systems
- reproducible notebook pipelines

Extensions should preserve provenance, versioning, deterministic checks, non-diagnostic boundaries, and qualified human review.

## Example applications

F64 can serve as a reference architecture for:

- EEG research pipelines
- neurotechnology studies
- cognitive neuroscience experiments
- sleep research
- brain-computer interface research
- biomarker development
- signal-processing education
- wearable EEG research
- preprocessing benchmarking
- reproducibility studies

## Design principles

1. Verify provenance before analysis.
2. Treat channel and sampling metadata as first-class evidence.
3. Version preprocessing choices explicitly.
4. Make artifact burden visible.
5. Never let preprocessing silently erase uncertainty.
6. Trace every feature to its processing configuration.
7. Separate research interpretation from diagnosis.
8. Escalate possible clinically significant patterns to experts.
9. Fail closed when signal quality or metadata are inadequate.
10. Keep consequential interpretation and treatment authority with qualified humans.

## Documentation

Additional architecture documentation is available under `docs/`, including `docs/ARCHITECTURE.md`.

## Citation and reuse

This repository is intended to function as a technical reference for governed multi-agent EEG analysis architecture. When adapting it, preserve the repository's provenance, governance, evaluation, and human-review patterns so downstream users can understand exactly how analysis results were produced.

## Responsible use

Use F64 as an EEG research and engineering reference. Validate acquisition metadata, preprocessing, artifact handling, feature definitions, statistics, reproducibility and interpretation boundaries against the actual study protocol and qualified domain expertise before consequential use.