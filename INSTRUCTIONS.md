# REGEX — Instructions

## Prerequisites
- Git, a browser, and (optional) a local Ollama daemon at `http://127.0.0.1:11434` (see `SOP-OllamaDefault.md`).

## Play it
Open `PLAY.html` in a browser. It works offline and walks you through each step below. Progress is kept in your browser only.

## Run it
1. **Open the ledger** — Load the corpus manifest and its SHA-256 list.
2. **Append only** — Add new entries as new files; never edit or delete existing ones.
3. **Verify** — Re-hash the corpus and compare with the manifest.
4. **Summon the lens** — Before any external act, request a go/no-go from the coordinator.
5. **Seal** — Write a new manifest version and commit.

## Guardrails
- Write-forward: every run appends; nothing is overwritten or deleted.
- Any external act (posting, sending, publishing) needs explicit owner approval.
- Run a secret scan before every commit.
