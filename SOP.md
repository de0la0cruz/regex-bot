# SOP — REGEX & SApp0 Pipeline

1. **Lens first:** Summon GbotAR0 measure/context before any external act.
2. **Write-forward:** Never overwrite prior essays, manifests, or handoffs; append `.vN` + `.sha256`.
3. **Registry rule:** Always build against the newest completed, checksum-verified registry & Exchange (`registry.v11.yaml` / `REGULAR_EXCHANGE.v5.json`).
4. **Parallel podcast lane:** Run podcast packaging/publishing in parallel without interrupting active video generation or posting.
5. **Tracking:** Every publication attempt logs either a verified public permalink or an explicit blocker reason in `PUBLICATION_MANIFEST` and updates `POSTING_DASHBOARD.html`.
6. **Double-ledger:** Append every real action to `ledger/cosmos_chain.jsonl` with source, host, dated one-sentence summary, and SHA-256 chain link; sync across Studio, Box, Mini, and Air.

7. **ElevenLabs Voice SOP (2026-12-03):** All new video and podcast narration uses female/male voices in French or English as specified via **ElevenLabs AI** (owner's Creator-level subscription) driven through Chrome, replacing prior ChatGPT app UK voices for all new audio moving forward. Run voice generation in parallel via spawned worker without interrupting active video assembly.

8. **Edgar's AI Applications control-room schematic (2026-12-03):** Treat the Cloudflare Workers Free + SQLite Durable Objects + Agents SDK schematic as the app-structure standard. REGEX contributes only a registry entry (name, slug, group `02-independent-bot-apps`, public repo link, ledger tip); never paths, content, or secrets. AGNG2 stays pointer-only. Writes stay behind the owner key; public routes are read-only. Report measured state only (heartbeat seen, ledger `VALID`); never call the system LIVE on our own.
