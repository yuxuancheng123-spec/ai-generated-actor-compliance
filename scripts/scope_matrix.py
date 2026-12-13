"""Reproduce the portfolio's eight decision traces: python -m scripts.scope_matrix."""
import json
from itertools import product

from backend.app.rules import RULE_VERSION, assess_case
from backend.app.schemas import CaseIntake


def cases():
    for commercial, voice, motion in product(("yes", "no"), ("verified", "expired"), ("verified", "unknown")):
        yield {
            "case_id": f"AD-{commercial}-{voice}-{motion}",
            "title": "Synthetic ad review",
            "requester": {"requester_type": "brand_advertiser"},
            "represented_person": {
                "person_type": "ordinary_person", "identity_verification": "verified",
                "is_minor": "no", "is_public_figure": "no",
            },
            "source_media": {"media_types": ["voice_sample", "motion_capture"]},
            "intended_use": {
                "use_case": "advertisement", "commercial_use": "yes", "sensitive_context": "none",
                "distribution_regions": ["china"], "includes_training_use": "no",
            },
            "consent": {
                "consent_status": "verified", "commercial_use_authorized": commercial,
                "voice_scope": voice, "motion_scope": motion, "performance_scope": "verified",
                "territory": ["china"], "duration_end": "2027-12-31", "revocation_path": "documented",
            },
            "disclosure_plan": {
                "visible_label": "verified", "machine_readable_metadata": "verified", "watermark": "verified",
            },
            "provenance_controls": {"output_hash_registry": "verified", "export_event_logged": "verified"},
        }


def snapshot():
    rows = []
    for case in cases():
        result = assess_case(CaseIntake.model_validate(case))
        rows.append({
            "id": case["case_id"],
            "rules": [rule.rule_id for rule in result.triggered_rules],
            "score": result.total_score,
            "decision": result.decision.value,
            "path": result.reviewer_path,
            "gaps": result.missing_information,
        })
    return {"version": RULE_VERSION, "rows": rows}


if __name__ == "__main__":
    print(json.dumps(snapshot(), indent=2))
