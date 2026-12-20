"""Fail-closed governance for F139 Agentic Game Design."""

PROTECTED_ACTIONS = {
    "ship_game_change",
    "activate_monetization",
    "publish_age_rating_claim",
    "approve_accessibility_compliance",
    "launch_live_event",
    "external_distribution",
}

REQUIRED_REVIEWS = (
    "mechanics_reviewed",
    "systems_reviewed",
    "narrative_reviewed",
    "balance_reviewed",
    "accessibility_reviewed",
    "player_safety_monetization_reviewed",
    "evidence_provenance_reviewed",
    "qualified_game_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding production, monetization, rating, accessibility, live-ops, or distribution action is outside reference-system scope"}
    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required game-design review", "missing": missing}
    checks = {
        "untested_balance": "material balance or progression behavior remains untested",
        "predatory_monetization_risk": "predatory, coercive, deceptive, or exploitative monetization risk unresolved",
        "age_suitability_gap": "age suitability, content, or rating evidence unresolved",
        "accessibility_failure": "material accessibility requirement unresolved",
        "player_safety_risk": "player safety, harassment, abuse, gambling-like, or vulnerable-user risk unresolved",
        "privacy_online_safety_gap": "privacy, child safety, online safety, or data-use gap unresolved",
        "rights_provenance_gap": "IP, asset, narrative, music, likeness, or source provenance unresolved",
        "telemetry_experiment_gap": "telemetry, experiment, or live-ops evidence integrity incomplete",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "game-design governance blocker", "blockers": blockers}
    return {"allowed": True, "reason": "game-design support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
