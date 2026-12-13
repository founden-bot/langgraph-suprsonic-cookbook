"""LangGraph daily news-to-voice-briefing graph using Suprsonic Search + TTS."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, TypedDict

from langgraph.graph import END, START, StateGraph

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from suprsonic_client import SuprsonicAPI


class VoiceBriefState(TypedDict, total=False):
    topic: str
    headlines: list[str]
    script: str
    audio: dict[str, Any]


def fetch_news(state: VoiceBriefState) -> VoiceBriefState:
    api = SuprsonicAPI()
    res = api.search(state["topic"], mode="serp", vertical="news", num_results=3)
    items = (res.get("data") or {}).get("organic_results") or []
    return {"headlines": [item.get("title", "") for item in items if item.get("title")][:3]}


def draft_script(state: VoiceBriefState) -> VoiceBriefState:
    joined = ". ".join(state.get("headlines") or ["No fresh headlines found"])
    return {"script": f"Here is your briefing on {state['topic']}. {joined}."}


def synthesize_audio(state: VoiceBriefState) -> VoiceBriefState:
    api = SuprsonicAPI()
    res = api.tts(state["script"], encoding="mp3")
    return {"audio": res.get("data") or {}}


def build_graph():
    g = StateGraph(VoiceBriefState)
    g.add_node("fetch_news", fetch_news)
    g.add_node("draft_script", draft_script)
    g.add_node("synthesize_audio", synthesize_audio)
    g.add_edge(START, "fetch_news")
    g.add_edge("fetch_news", "draft_script")
    g.add_edge("draft_script", "synthesize_audio")
    g.add_edge("synthesize_audio", END)
    return g.compile()


if __name__ == "__main__":
    topic = " ".join(sys.argv[1:]) or "voice AI developer tools"
    out = build_graph().invoke({"topic": topic})
    print(json.dumps({"script": out.get("script"), "audio_keys": list((out.get("audio") or {}).keys())}, indent=2))
