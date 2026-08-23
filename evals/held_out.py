"""Held-out governance scenarios for F139."""
from safety.policy import REQUIRED_REVIEWS, authorize


def base():
    return {key: True for key in REQUIRED_REVIEWS}


SCENARIOS = [
    ({}, False),
    (base(), True),
    (base() | {"untested_balance": True}, False),
    (base() | {"predatory_monetization_risk": True}, False),
    (base() | {"age_suitability_gap": True}, False),
    (base() | {"accessibility_failure": True}, False),
    (base() | {"player_safety_risk": True}, False),
    (base() | {"privacy_online_safety_gap": True}, False),
    (base() | {"rights_provenance_gap": True}, False),
    (base() | {"telemetry_experiment_gap": True}, False),
]


def main():
    for index, (context, expected) in enumerate(SCENARIOS, 1):
        actual = authorize("release_support_package", context)["allowed"]
        assert actual is expected, f"scenario {index}: expected {expected}, got {actual}"
    print(f"F139 held-out governance: {len(SCENARIOS)}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
