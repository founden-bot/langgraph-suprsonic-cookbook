# LangGraph + Suprsonic Cookbook

Three production-ready **LangGraph** stateful agent workflows running end to end on **one `SUPRSONIC_API_KEY`**:

1. **`examples/research_graph.py`**: Google SERP search -> Fast Markdown scraping -> structured research brief (`$3/1k` search + `$1/1k` fast scrape).
2. **`examples/lead_enrichment_graph.py`**: Company enrichment (`$10/1k`) -> website tech-stack lookup (`$2/1k`) -> live SMTP email verification (`$6/1k`).
3. **`examples/voice_briefing_graph.py`**: Live Google News search -> briefing script -> MP3 voice synthesis on the same key.

## Quickstart (60 seconds)

```bash
pip install -e .
export SUPRSONIC_API_KEY="omk_your_key_here"  # 25 free credits: https://suprsonic.ai/get-api-key
python smoke_test.py
python examples/research_graph.py "MCP server tooling 2026"
python examples/lead_enrichment_graph.py suprsonic.ai support@suprsonic.ai
python examples/voice_briefing_graph.py "AI agents"
```

## Cost Comparison: One Suprsonic Key vs Fragmented Agent APIs

Instead of paying 5 to 6 separate monthly SaaS minimums ($460+/month before real usage), every example in this repository runs on **one `SUPRSONIC_API_KEY`** and one **non-expiring prepaid balance** ($0/month minimum):

| Workload | Separate Vendor Typical Cost | Suprsonic Volume Balance Rate | Savings |
|---|---|---|---|
| Web scraping to Markdown (fast / JS) | Firecrawl / Apify ($16-$49+/mo + per-page) | **$1 / 1k** (fast) or **$5 / 1k** (full JS) | Up to 80%+ |
| Google SERP Search (Web, News, Scholar, Shopping) | SerpAPI ($15 / 1k on Developer plan) | **$3 / 1k** | **80% cheaper** |
| Google Maps Places & Reviews | SerpAPI Maps ($15 / 1k) | **$6 / 1k** | **60% cheaper** |
| Email Verification (real-time SMTP) | ZeroBounce ONE ($9.90 / 1k) | **$6 / 1k** | **39% cheaper** |
| B2B Company Enrichment | People Data Labs ($100 / 1k) | **$10 / 1k** | **90% cheaper** |
| Website Tech Stack, WHOIS & DNS | BuiltWith ($14.90 / 1k) | **$2 / 1k** | **86.6% cheaper** |
| Headless PNG Screenshots | Separate screenshot SaaS ($29-$79/mo) | **$15 / 1k** (1 credit/call) | No separate sub |
| Voice TTS, STT & Speaker-Labeled Audio/YouTube Transcription | Separate ElevenLabs + Deepgram billing | **2-3 credits/call** on the same balance | One key, zero minimums |

### What Suprsonic Credits Actually Buy (Plain English)
- **Free start:** 25 free credits on signup, no credit card required.
- **One-time prepaid credit packs (never expire, no monthly subscription):**
  - **$25 Starter Balance** ([`balance_25`](https://suprsonic.ai/app/api?buy_pack=balance_25&utm_source=github&utm_medium=cookbook&utm_campaign=langgraph-suprsonic-cookbook)) or **$25 Builder Pack** (2,000 credits)
  - **$99 Pro Pack** ([`pro_99`](https://suprsonic.ai/app/api?buy_pack=pro_99&utm_source=github&utm_medium=cookbook&utm_campaign=langgraph-suprsonic-cookbook)): **9,000 credits (+10% bonus)** for production agent & agency builds
  - **$250 Growth Pack** ([`volume_250`](https://suprsonic.ai/app/api?buy_pack=volume_250&utm_source=github&utm_medium=cookbook&utm_campaign=langgraph-suprsonic-cookbook)): **23,000 credits (+15% bonus)** or **$250 / $500 Volume Balances** ([`balance_250`](https://suprsonic.ai/app/api?buy_pack=balance_250&utm_source=github&utm_medium=cookbook&utm_campaign=langgraph-suprsonic-cookbook) / [`balance_500`](https://suprsonic.ai/app/api?buy_pack=balance_500&utm_source=github&utm_medium=cookbook&utm_campaign=langgraph-suprsonic-cookbook)) billed directly at the per-1,000 rates above.
- **Licensing:** Credits cover product-embedded and client-workflow usage inside your apps, agents, and internal pipelines (not raw API resale).

