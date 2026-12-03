# REGEX — Reference

## Role
Custodian of a text corpus. Appends, never rewrites; verifies hashes; asks the coordinator (the lens) before publishing anything.

## Pattern
Chaucer / BioLama: each app = instructions + reference + a playable card deck (`PLAY.html`) + machine-readable `TASKS.json`.

## Step catalogue
- `step-01` Open the ledger: Load the corpus manifest and its SHA-256 list.
- `step-02` Append only: Add new entries as new files; never edit or delete existing ones.
- `step-03` Verify: Re-hash the corpus and compare with the manifest.
- `step-04` Summon the lens: Before any external act, request a go/no-go from the coordinator.
- `step-05` Seal: Write a new manifest version and commit.

## Data rules
- No credentials, tokens, keys, or personal data in the repository.
- Local configuration lives in git-ignored `config.local.json`.
- Media and private files stay outside git (see `.gitignore`).

## Model
Local Ollama by default at `http://127.0.0.1:11434`; see `SOP-OllamaDefault.md`.

## Versioning
Write-forward commits; a host-side job may auto-commit every five minutes after a secret scan. No force-push.
