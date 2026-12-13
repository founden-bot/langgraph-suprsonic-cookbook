"""LangGraph stateful web-research graph using one Suprsonic API key."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from suprsonic_client import SuprsonicAPI


class ResearchState(TypedDict, total=False):
    topic: str
    urls: list[str]
    pages: list[dict[str, str]]
    brief: str


def search_node(state: ResearchState) -> ResearchState:
    api = SuprsonicAPI()
    res = api.search(state["topic"], mode="serp", num_results=3)
    organic = (res.get("data") or {}).get("organic_results") or []
    urls = [item["url"] for item in organic if item.get("url")][:3]
    return {"urls": urls}


def scrape_node(state: ResearchState) -> ResearchState:
    api = SuprsonicAPI()
    pages: list[dict[str, str]] = []
    for url in state.get("urls", []):
        res = api.scrape(url, mode="fast", output="markdown")
        data = res.get("data") or {}
        pages.append({
            "url": url,
            "title": str(data.get("title") or ""),
            "excerpt": str(data.get("content") or "")[:1200],
        })
    return {"pages": pages}


def compile_brief_node(state: ResearchState) -> ResearchState:
    lines = [f"# Research Brief: {state['topic']}", ""]
    for idx, page in enumerate(state.get("pages", []), 1):
        lines.append(f"## {idx}. {page['title'] or page['url']}")
        lines.append(f"Source: {page['url']}")
        lines.append(page["excerpt"][:500])
        lines.append("")
    return {"brief": "\n".join(lines)}


def build_graph():
    graph = StateGraph(ResearchState)
    graph.add_node("search", search_node)
    graph.add_node("scrape", scrape_node)
    graph.add_node("compile_brief", compile_brief_node)
    graph.add_edge(START, "search")
    graph.add_edge("search", "scrape")
    graph.add_edge("scrape", "compile_brief")
    graph.add_edge("compile_brief", END)
    return graph.compile()


if __name__ == "__main__":
    topic = " ".join(sys.argv[1:]) or "AI agent API consolidation benchmarks 2026"
    app = build_graph()
    out = app.invoke({"topic": topic})
    print(json.dumps({"urls": out.get("urls", []), "brief_preview": out.get("brief", "")[:800]}, indent=2))
