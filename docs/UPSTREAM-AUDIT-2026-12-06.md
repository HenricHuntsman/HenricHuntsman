# Upstream audit — 6 December 2026

Connected GitHub inventory: 58 repositories, 46 public. Nine public forks checked against upstream default branches. Counts are commit graph divergence, not quality measurements.

| Fork | Upstream | Ahead | Behind | Action |
| --- | --- | ---: | ---: | --- |
| llm.asm | alesha-pro/llm.asm | 0 | 0 | Maintain |
| mini-AGI | volotat/mini-AGI | 140 | 20 | Preserve custom work; test integration branch |
| codex | openai/codex | 1 | 11980 | Preserve custom commit; investigate fresh upstream baseline |
| continue | continuedev/continue | 1 | 77 | Review custom commit and test merge |
| gemini-cli | google-gemini/gemini-cli | 1 | 1357 | Preserve custom commit; test update |
| kilocode | Kilo-Org/kilocode | 0 | 1448 | Fast-forward candidate after fresh verification |
| kilocode-legacy | Kilo-Org/kilocode-legacy | 0 | 0 | Review retention |
| Nexus | Numerio/Nexus | 0 | 0 | Maintain |
| Stela | tylertms/Stela | unknown | unknown | Compare returned no common ancestor; investigate |

Active original development: DragonNova-LLM and DragonNova-Studio (December 6 pushes). Remaining repositories require activity, CI, upstream and unique-history review. No deletion, archive, sync or code repair performed. Private repository names excluded.

## Recovery rules

1. Preserve all refs in a verified local mirror and bundle before destructive decisions. Include LFS objects and separate issue/release exports where applicable.
2. Never force-push or overwrite divergent custom work. Use a separate integration branch.
3. Review CI and run relevant tests before merging.
4. Archive only after dependency and retention review; delete only after explicit selection and verified backup.
