# Suprsonic Unified API for Q1 2027 AI Agents & Automation Workflows (28 Tools, One API Key)

Use **one Suprsonic API key (`omk_...`)** across **MCP servers, n8n, Make.com, Zapier, Google ADK (Gemini), OpenAI Agents SDK, Claude Code, Cursor, LangChain/LangGraph, CrewAI, and PydanticAI**.

- **Get an API key (25 free credits, no card required):** https://suprsonic.ai/get-api-key
- **One-time non-expiring credit packs:** $9 Starter Pack (500 credits), $25 Builder Pack (2,000 credits), $29 Developer Pack (2,500 credits), up to $250 Growth Pack (23,000 credits) at https://suprsonic.ai/plans
- **Recurring API plan:** Pro at $29/mo with optional auto-top-up at https://suprsonic.ai/plans
- **Keyless pay-per-call (x402 Base USDC & Stripe MPP Tempo USDC.e):** 28 endpoints ($0.01-$0.18/call, no signup) at https://suprsonic.ai/pay-per-call

## 1. Hosted Streamable HTTP MCP Servers (Zero Local Install)

- **All 28 tools (`ai.suprsonic/mcp`):** `https://suprsonic.ai/v1/mcp`
- **Web Search, Scrape, Screenshots & Research (`ai.suprsonic/web-search-scrape`):** `https://suprsonic.ai/v1/mcp/web`
- **B2B Company Enrichment, Email & Phone Verification (`ai.suprsonic/b2b-email-enrichment`):** `https://suprsonic.ai/v1/mcp/enrich`
- **Voice TTS, Speaker-Diarized STT & Subtitles (`ai.suprsonic/voice-tts-stt`):** `https://suprsonic.ai/v1/mcp/voice`
- **Video Download, Watch, Ad Breakdown & Transcripts (`ai.suprsonic/video-download-transcript`):** `https://suprsonic.ai/v1/mcp/video`

### Claude Code
```bash
claude mcp add --transport http suprsonic https://suprsonic.ai/v1/mcp --header "Authorization: Bearer $SUPRSONIC_API_KEY"
```

### Cursor / Windsurf / VS Code (`mcp.json`)
```json
{
  "mcpServers": {
    "suprsonic": {
      "url": "https://suprsonic.ai/v1/mcp",
      "headers": { "Authorization": "Bearer ${env:SUPRSONIC_API_KEY}" }
    }
  }
}
```

### Gemini CLI
```bash
gemini extensions install https://github.com/founden-bot/suprsonic-gemini-extension
```

## 2. Python & TypeScript Agent SDK Packages

- **Google ADK (Gemini):** `pip install google-adk-suprsonic` | `npm install google-adk-suprsonic`
- **OpenAI Agents SDK:** `pip install openai-agents-suprsonic` | `npm install openai-agents-suprsonic`
- **LangChain & LangGraph:** `pip install langchain-suprsonic` | `npm install langchain-suprsonic`
- **LlamaIndex:** `pip install llama-index-tools-suprsonic` | `npm install llamaindex-suprsonic`
- **Vercel AI SDK:** `npm install suprsonic-ai-sdk`
- **Core SDKs:** `pip install suprsonic` | `npm install suprsonic` | `npx -y suprsonic-mcp`

## 3. Workflow Automation (n8n, Make.com, Zapier)

- **n8n Verified Community Node (SLSA provenance):** `npm install n8n-nodes-suprsonic` (v0.3.2, 28 endpoints + 7 downloadable JSON blueprints at https://suprsonic.ai/integrations/n8n)
- **Official Make.com App (live across all zones):** Search "Suprsonic" in Make.com (blueprints at https://suprsonic.ai/integrations/make)
- **Zapier:** https://suprsonic.ai/integrations/zapier

## 4. All 28 Capabilities on One Key

| Category | Capabilities |
|---|---|
| Web & Search | `search` (Google Web/News/Scholar/Shopping/Maps/Reviews), `scrape` (JS & anti-bot Markdown), `screenshot`, `research`, `site-intel`, `domains` |
| B2B Verification & Data | `companies`, `emails`, `email-verify`, `phone-verify`, `profiles` |
| Voice & Audio | `tts`, `stt`, `transcribe`, `subtitle`, `sound-generate` |
| Video & Creative | `video-download`, `video-info`, `video-watch`, `ad-breakdown` |
| Documents & Media | `documents`, `invoice-parse`, `file-convert`, `images`, `bg-remove`, `code-execute`, `sms` |
