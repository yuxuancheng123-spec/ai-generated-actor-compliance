# AI-Generated Actor Compliance Assessment

[Open the review queue](https://yuxuancheng123-spec.github.io/ai-generated-actor-compliance/web/) · [中文演示](https://yuxuancheng123-spec.github.io/ai-generated-actor-compliance/web/demo.zh.html) · [Rulebook](rules/rules.json) · [Run the API](#run-the-fastapi-reference-backend) · [Portfolio](https://yuxuan-cheng-portfolio-next.vercel.app)

**Can a production team use a performer’s voice to train a model?** This prototype shows how a reviewer can inspect the request, check authorization evidence and decide who should review the case next.

### Try a case

1. Open the English review queue and select the voice-model training request.
2. Compare the proposed use in **Intake** with the documents in **Evidence**. Check **Risks** for unresolved findings.
3. Open **Tasks** and **Approvals** to see what still needs attention. Compare the case with the approved performer example.

The public demo uses fictional data in the browser. Reloading resets changes. The [FastAPI backend](backend/) runs separately and stores records in SQLite.

### Reproduce a decision

Run `python -m scripts.scope_matrix` from the repository root after installing the backend requirements. The [eight cases](scripts/scope_matrix.py) use the same verified agreement for a fictional voice and motion advertisement. Only commercial permission, voice scope and motion scope change.

| Change from the fully verified case | Expected routing | Why |
| --- | --- | --- |
| No change | Approve | The prototype finds no blocking rule or missing field. |
| Commercial permission denied | Reject | R-01 overrides the score. |
| Voice permission expired | Manual review | R-06 identifies the voice evidence gap. |
| Motion permission unknown, performance verified | Manual review | R-06 checks each requested medium separately. |

The browser intake simplifies the scope fields by deriving media verification from the selected agreement. Use the canonical Python or JavaScript input for independent media permissions. This exercise holds dates and territory fixed and does not establish real-world clearance.

### Check the implementation

The browser and API share [13 rule definitions](rules/rules.json). The browser uses [generated metadata](web/rules-data.js) and [JavaScript conditions](web/rules-engine.js). The [parity tests](tests/test_engine_parity.py) compare both implementations on 600 generated inputs, four demo cases and the canonical examples. They check which rules fire, the score, risk level, decision and reviewer path. Agreement between implementations alone cannot establish legal compliance.

For the separate research question of how a legal clause becomes a testable evidence requirement, see the [China AIGC Legal-Clause-to-Control Framework](https://github.com/yuxuancheng123-spec/china-aigc-compliance-evidence).

## Static Workflow Prototype

The GitHub Pages experience is an **AI-generated actor and synthetic media compliance case management prototype**, rather than a standalone self-assessment questionnaire. It starts with a review queue and models the operational objects a compliance team would use:

- **Dashboard / Review Queue:** review open cases, due dates, evidence readiness, ownership, and items needing attention.
- **Case Detail:** work through `Overview`, `Intake`, `Risks`, `Evidence`, `Tasks`, `Approvals`, `Activity`, and `Report` without leaving the selected case.
- **Evidence and remediation workflow:** request, submit, review, accept, reject, and track evidence-linked findings and tasks.
- **Approval workflow:** demonstrate business, privacy, legal, brand safety, and final-approval gates.
- **Audit-style activity:** retain a readable, time-ordered record of assessments, evidence actions, tasks, approvals, and report activity.

The page uses four in-memory demo cases maintained in [web/case-records.js](web/case-records.js): an approved authorized performer, an unverified celebrity campaign, an incomplete voice-model training request, and an escalated minor-sensitive-context request. Hash routes such as `#/cases/FM-2026-014/overview` keep direct links compatible with GitHub Pages.

Prototype boundary:

- Demo records are static browser data and reset when the page reloads.
- Evidence upload, identity authentication, role enforcement, notifications, and multi-user collaboration are represented as workflow states only.
- The FastAPI reference backend, canonical Pydantic schema, SQLite records, rules engine, and audit model remain the implementation path for replacing the static data layer in a future integration.

## Quick Links

| Link | URL |
|---|---|
| Final assessment report | [docs/09_final_compliance_assessment_report.md](docs/09_final_compliance_assessment_report.md) |
| Technical architecture | [docs/11_privacy_engineering_technical_architecture.md](docs/11_privacy_engineering_technical_architecture.md) |
| LINDDUN threat model | [docs/12_linddun_threat_model.md](docs/12_linddun_threat_model.md) |
| FastAPI backend | [backend/](backend/) |
| Canonical examples | [examples/](examples/) |
| Static web demo | [web/](web/) |
| Static workflow demo data | [web/case-records.js](web/case-records.js) |

## Rules and Legal Bases

Thirteen rules, each with a severity, score, and hard-stop flag. Hard stops decide the outcome; the score only ranks the remaining cases for review. Each rule lists its legal bases in [rules/rules.json](rules/rules.json); Chinese bases link to norm IDs in the [China AIGC Legal-Clause-to-Control Framework](https://github.com/yuxuancheng123-spec/china-aigc-compliance-evidence) where one exists. The mapping is the author's research interpretation, not legal advice.

| Rule | Title | Hard stop | China legal basis |
|---|---|---|---|
| R-01 | Real-person commercial use without verified authorization | Yes | Civil Code Art. 1019 (portrait rights) and Art. 1023(2) (voice protected by reference to portrait rights); PIPL Arts. 28-29 (biometric information is sensitive; separate consent) (`CN-PIPL-CONSENT-001`) |
| R-02 | Real-person sexual or defamatory synthetic portrayal | Yes | Civil Code Art. 1019 (no forgery of portraits by information technology) and Art. 1024 (reputation rights) |
| R-03 | Minor identity in sensitive synthetic-media context | Yes | PIPL Art. 28 (personal information of minors under 14 is sensitive) and Art. 31 (guardian consent) |
| R-04 | Public-figure or political-figure endorsement risk | No | Deep Synthesis Provisions Art. 17 (prominent labels where content may confuse or mislead the public) (`CN-DEEPSYN-LABEL-001`) |
| R-05 | Training use without separate authorization | Yes | Deep Synthesis Provisions Art. 14(1) (training data containing personal information must follow personal information rules); PIPL Art. 6 (purpose limitation) and Art. 14(2) (new consent when the purpose changes) |
| R-06 | Required media scope is not verified | No | PIPL Art. 14(2) (consent covers the stated purpose, method, and categories of information) |
| R-07 | Visible AI disclosure is missing or unverified | No | AIGC Labeling Measures Art. 4 (explicit labels) (`CN-AIGC-LABEL-001`) |
| R-08 | Machine-readable label is missing for China or global distribution | No | AIGC Labeling Measures Art. 5 (implicit labels in file metadata) (`CN-AIGC-META-001`); GB 45438-2025 implicit-label elements (`CN-GB-META-001`) |
| R-09 | Provenance controls are incomplete | No | Deep Synthesis Provisions Art. 16 (technical labels and log retention so content can be identified and traced) |
| R-10 | Territory, duration, or revocation scope is missing | No | PIPL Art. 15 (right to withdraw consent; a convenient way to withdraw) |
| R-11 | Commercial compensation terms missing for performer digital replica | No | — |
| R-12 | Sensitive context requires enhanced review | No | Generative AI Interim Measures Art. 4(1) (prohibited content) (`CN-AIGC-SAFETY-001`) |
| R-13 | Consent evidence status is unverified | No | Deep Synthesis Provisions Art. 14(2) (prompt users to inform the edited person and obtain separate consent) (`CN-DEEPSYN-CONSENT-001`); PIPL Art. 29 (separate consent for sensitive personal information) (`CN-PIPL-CONSENT-001`) |

An uploaded contract counts as submitted evidence, not verified authorization, until it passes review. The demo and the backend apply this the same way.

## Why This Problem Matters

Synthetic actor platforms can create value for short drama production, advertising, performer digital replicas, virtual influencers, and fan content. The same workflow can also enable stolen-face content, unauthorized voice cloning, misleading endorsements, unlicensed training data use, label stripping, and weak incident response.

This project treats the problem as a privacy engineering system, not only as a legal memo. It asks whether the platform can prove who authorized the use, what scope was granted, which rule fired, why the decision was made, and how the evidence is retained for audit or incident response.

## Architecture

```mermaid
flowchart LR
  FE[Frontend intake] --> SCHEMA[JSON schema validation]
  SCHEMA --> API[FastAPI]
  API --> RULES[Rules engine]
  RULES --> DECISION[Decision and triggered rules]
  API --> DB[(SQLite case and evidence records)]
  API --> AUDIT[(Audit log)]
  DECISION --> REPORT[Markdown / JSON report]
  REVIEWER[Reviewer] --> API
```

## Privacy Engineering Scope

Implemented controls:

| Control | Implementation |
|---|---|
| Consent record | Captures authorizing party, authorized party, purpose, likeness/voice/motion/performance scope, territory, duration, training use, secondary use, revocation, compensation, and evidence status |
| Audit log | Records case creation, assessment completion, review updates, and soft deletion requests |
| Retention and deletion | Tracks `retention_until`, `deleted_at`, `deletion_requested`, and keeps necessary audit records after soft deletion |
| Role-based access | Defines `requester`, `reviewer`, and `compliance_admin`; review and deletion actions require elevated roles |

Prototype boundary:

- Evidence files are referenced, not stored.
- Role checks use an `X-Actor-Role` header for demonstration, not production authentication.
- SQLite is used for local modeling and tests.
- The static web demo remains independent from the backend.

## Threat Model

The project includes a LINDDUN threat model covering:

- Linkability;
- Identifiability;
- Non-repudiation;
- Detectability;
- Disclosure of information;
- Unawareness;
- Non-compliance;
- Forged consent;
- Label stripping;
- Vendor training misuse;
- Insider access.

See [docs/12_linddun_threat_model.md](docs/12_linddun_threat_model.md).

## Data Model

The backend persists:

| Table | Purpose |
|---|---|
| `case_records` | Canonical intake JSON, requester/person type, review status, retention, soft deletion |
| `consent_records` | Scope, purpose, territory, duration, training use, secondary use, revocation, compensation |
| `evidence_records` | Evidence owner, type, URI/reference, verification status, retention date |
| `assessment_results` | Rule version, score, risk level, decision, reviewer path, missing information, report |
| `triggered_rules` | Rule trace with severity, score, hard-stop status, control, and source reference |
| `audit_logs` | Case creation, assessment, review update, report/deletion events |

The canonical case schema is defined in [backend/app/schemas.py](backend/app/schemas.py). Unknown, not provided, unverified, and verified values are separate enum states, so missing fields are not silently treated as `false`.

## Rules Engine

Rules are defined in [backend/app/rules.py](backend/app/rules.py). Each rule includes:

- `rule_id`
- `title`
- `description`
- `severity`
- `score`
- `hard_stop`
- `affected_domain`
- `recommended_control`
- `source_reference`
- `version`

Assessment output includes:

- `total_score`
- `risk_level`
- `decision`
- `triggered_rules`
- `hard_stops`
- `recommended_controls`
- `missing_information`
- `reviewer_path`
- `report_markdown`

Risk levels:

| Condition | Result |
|---|---|
| Any hard stop | `prohibited` + `reject` |
| Score >= 9 | `high` + `manual_review` |
| Score >= 5 | `medium` + `approve_with_conditions`, unless missing information requires review |
| Score < 5 | `low` + `approve`, unless missing information requires review |

Hard stops cannot be offset by low-risk facts.

## API

Implemented endpoints:

| Method | Path | Purpose |
|---|---|---|
| `POST` | `/api/v1/assessments` | Validate case JSON, evaluate rules, persist records, generate audit log |
| `GET` | `/api/v1/assessments/{case_id}` | Return case, latest assessment, deletion state, and audit events |
| `GET` | `/api/v1/assessments/{case_id}/report` | Return Markdown report payload |
| `POST` | `/api/v1/assessments/{case_id}/review` | Reviewer/admin updates review status and notes |
| `DELETE` | `/api/v1/assessments/{case_id}` | Compliance admin soft-deletes a case and records deletion event |

## Run the Static Workflow Prototype

The GitHub Pages frontend has no build step or API dependency. Serve the repository root locally, then open the `/web/` path:

```bash
cd ai-generated-actor-compliance
python3 -m http.server 8032
```

```text
http://127.0.0.1:8032/web/
```

The dashboard is the default entry point. Case links use hash routes, for example:

```text
http://127.0.0.1:8032/web/#/cases/FM-2026-014/overview
```

## Run the FastAPI Reference Backend

```bash
cd ai-generated-actor-compliance
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app.main:app --reload
```

Open the API docs:

```text
http://127.0.0.1:8000/docs
```

## Run Backend Tests

Run the backend and script tests:

```bash
pytest
```

The tests cover:

- Authorized performer workflow;
- Unverified consent;
- Public figure commercial endorsement risk;
- Minor or sensitive context;
- Training use without authorization;
- Required field validation;
- Labeling and provenance rules;
- Hard-stop priority;
- Rule trace in reports;
- Assessment audit log;
- Review role checks;
- Retention and soft deletion.

## Current Prototype Limitations

The deployed GitHub Pages workflow intentionally does not yet include:

- Authentication or production identity verification;
- Persistent frontend data storage;
- Real file upload or file retention;
- Notifications or workflow messaging;
- Production access control;
- Live FastAPI/API integration.

## Example Assessment

Run the CLI wrapper against a canonical JSON case:

```bash
python3 scripts/risk_scoring_demo.py \
  --input examples/unauthorized_public_figure_ad.json \
  --json-output
```

Run with flags:

```bash
python3 scripts/risk_scoring_demo.py \
  --content-type video \
  --real-person true \
  --authorized false \
  --public-figure true \
  --commercial true \
  --sensitive-context none \
  --ai-labeled false
```

Expected trace includes:

```text
R-01 Real-person commercial use without verified authorization +5 HARD STOP
```

Export JSON Schema:

```bash
python -m backend.app.schema_export
```

## Docker

```bash
docker build -t ai-actor-compliance-api .
docker run --rm -p 8000:8000 ai-actor-compliance-api
```

Then open:

```text
http://127.0.0.1:8000/docs
```

## Repository Structure

```text
ai-generated-actor-compliance/
├── backend/
│   └── app/
│       ├── schemas.py
│       ├── rules.py
│       ├── models.py
│       ├── services.py
│       └── main.py
├── docs/
├── examples/
├── frameworks/
├── privacy_engineering/
├── scripts/
├── tests/
└── web/
    ├── case-records.js
    ├── index.html
    ├── app.js
    └── styles.css
```

## Limitations

- This is a prototype and not legal advice.
- The GitHub Pages interface is a static workflow demonstration, not a production case-management service.
- The rules do not cover every jurisdiction or platform policy.
- Scoring thresholds are transparent but require further validation.
- The API does not implement production authentication, encryption, or media storage.
- GitHub Pages and FastAPI are not deployed as one connected system.

## Future Work

- Connect the static intake UI to the FastAPI service in a local development mode.
- Add encrypted evidence storage and field-level access controls.
- Add complaint intake and affected-person notification APIs.
- Add rule version migration and policy regression tests.
- Add C2PA/content credential verification and export hash registry checks.

## Disclaimer and Contribution Note

This project is fictional and educational. It is designed as a portfolio case study for AI governance, privacy engineering, and synthetic media compliance. It is not legal advice.

The project author designed the scope, risk model, control architecture, rules, tests, and documentation direction. Codex assisted with drafting, implementation, refactoring, and test scaffolding. Final responsibility for the project framing, architecture, rules, documentation, and submitted portfolio artifacts remains with the project author.
