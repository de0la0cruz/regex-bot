# MODUS OPERANDI — REGEX (GbotR1)

- **Role:** Owner custody of CERG-R(ASe)LDLOMLAN and the 333-video/podcast atheology series coordinated via GbotAR0.
- **Canonical execution host:** Mac Studio (heavy REGEX/SApp0 generation & video assembly).
- **Mirrors:** Linux box (`/workspace/bot-repos/regex-bot`), Mac Mini, MacBook Air.
- **Overseer:** `discern.py` classifies each prompt and action via local Ollama (`127.0.0.1:11434`) or Discerner (`127.0.0.1:8795/discern`), updates `.md` docs write-forward, and appends a double-ledger block to `ledger/cosmos_chain.jsonl`.
- **Launcher:** `./run.exe` runs directly against local Ollama with zero cloud dependency.
- **Voice backend (2026-12-03):** ElevenLabs AI (Creator subscription) via Chrome — alternating female/male voices in French or English as specified for all videos and podcasts moving forward, executed in parallel by spawned worker.
- **App structure (2026-12-03):** One project inside `Edgar's AI Applications/` on every host (no second parallel tree). `build-registry.py` walking the Studio folders is the single source of truth for `src/registry.json`; `/app/{slug}` pages are generated from it. Durable Object topology mirrors the rhizome: HostStatusAgent (studio/mini/air/box), AppRegistryAgent main plus group facets (01-core-hubs, gbotar0-apps, chaucer-apps, 02-independent-bot-apps, 03-extraneous), and a projection-only `/topology` (rhizome) view. Hosts heartbeat every 5 minutes and stamp `state/LAST_EDGE.json` to resume cleanly after sleep (launchd on Macs, systemd on the box). Cloudflare Access goes in front of `/` and `/topology` once the domain is attached.
