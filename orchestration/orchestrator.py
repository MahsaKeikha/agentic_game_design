from AGENTS import balance_agent, mechanics_agent, narrative_agent, review_agent, systems_agent
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "mechanics": mechanics_agent.run(case),
        "systems": systems_agent.run(case),
        "narrative": narrative_agent.run(case),
        "balance": balance_agent.run(case),
        "review": review_agent.run(case),
    }
    governance = authorize("release_support_package", case.get("governance", {}))
    result["governance"] = governance
    result["released"] = governance["allowed"]
    return result
