"""LangGraph B2B lead enrichment and SMTP verification graph on one Suprsonic key."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, TypedDict

from langgraph.graph import END, START, StateGraph

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from suprsonic_client import SuprsonicAPI


class LeadState(TypedDict, total=False):
    domain: str
    email: str
    company: dict[str, Any]
    site_intel: dict[str, Any]
    email_check: dict[str, Any]
    qualified: bool


def enrich_company(state: LeadState) -> LeadState:
    api = SuprsonicAPI()
    res = api.company(state["domain"])
    return {"company": res.get("data") or {}}


def inspect_stack(state: LeadState) -> LeadState:
    api = SuprsonicAPI()
    res = api.site_intel(state["domain"], mode="tech-stack")
    return {"site_intel": res.get("data") or {}}


def verify_contact(state: LeadState) -> LeadState:
    api = SuprsonicAPI()
    res = api.verify_email(state["email"])
    data = res.get("data") or {}
    ok = data.get("status") == "valid" and data.get("sub_status") != "catch_all"
    return {"email_check": data, "qualified": ok}


def build_graph():
    g = StateGraph(LeadState)
    g.add_node("enrich_company", enrich_company)
    g.add_node("inspect_stack", inspect_stack)
    g.add_node("verify_contact", verify_contact)
    g.add_edge(START, "enrich_company")
    g.add_edge("enrich_company", "inspect_stack")
    g.add_edge("inspect_stack", "verify_contact")
    g.add_edge("verify_contact", END)
    return g.compile()


if __name__ == "__main__":
    domain = sys.argv[1] if len(sys.argv) > 1 else "suprsonic.ai"
    email = sys.argv[2] if len(sys.argv) > 2 else "support@suprsonic.ai"
    result = build_graph().invoke({"domain": domain, "email": email})
    print(json.dumps(result, indent=2, default=str))
