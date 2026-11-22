"""MADO-X2 guardrail v2: strict structured output + verified action drives actuation.

Offline-tested only (see test_guardrail_v2.py); not exercised in the closed-loop run of the paper.
"""
import json

MU_NOM, MU_BOOST, LAM_NOM = 1 / 24.0, 1 / 12.0, 2 / 12.0
ALARM_Q = 5
OVERRIDE = {"gate": 1, "boost": 1}


def parse_action(raw: str):
    """Accept only a JSON object {"gate": 0|1, "boost": 0|1}; anything else is invalid (None)."""
    try:
        obj = json.loads(raw)
    except (TypeError, ValueError):
        return None
    if not isinstance(obj, dict) or set(obj) != {"gate", "boost"}:
        return None
    if any(type(obj[k]) is not int or obj[k] not in (0, 1) for k in obj):
        return None
    return {"gate": obj["gate"], "boost": obj["boost"]}


def drift(u):
    lam = (1 - u["gate"]) * LAM_NOM
    mu = MU_BOOST if u["boost"] else MU_NOM
    return lam - mu


def verify_action(q_oven: int, raw: str):
    """Return (u_verified, decision, drift_of_proposal or None)."""
    u = parse_action(raw)
    if q_oven < ALARM_Q:
        return (u if u is not None else {"gate": 0, "boost": 0}), ("accept" if u is not None else "invalid->nominal"), (drift(u) if u else None)
    if u is None:
        return dict(OVERRIDE), "override(invalid)", None
    d = drift(u)
    if d < 0:
        return u, "accept", d
    return dict(OVERRIDE), "override(drift>=0)", d


def actuation_payload(u_verified: dict) -> dict:
    """The command published to the plant is built from the VERIFIED action, not a fixed bundle."""
    return {"speed_boost": bool(u_verified["boost"]), "gate_upstream": bool(u_verified["gate"]), "reset_nominal": False}
