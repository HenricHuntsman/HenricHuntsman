# Christmas live GitHub review — 26 December 2026 (AEDT)

This is a point-in-time public engineering review, not a university assessment or endorsement. The sampled latest returned commits and push workflow/job queries were read directly from GitHub. The scope is 11 selected public repositories; this is not an all-repository build or a new hardware test. No private project records or local paths are published.

| Public repository | Observed commit | Push workflow results for this commit |
| --- | --- | --- |
| [DragonSilicon](https://github.com/HenricHuntsman/DragonSilicon) | [`ea2ce69dae96`](https://github.com/HenricHuntsman/DragonSilicon/commit/ea2ce69dae9675b375cf1979025f0f7717c9501f) | No push runs returned for this SHA |
| [Emberwing](https://github.com/HenricHuntsman/Emberwing) | [`d73893fef96a`](https://github.com/HenricHuntsman/Emberwing/commit/d73893fef96a5ecef2a005940ed3872184efbad8) | No push runs returned for this SHA |
| [DragonBox](https://github.com/HenricHuntsman/DragonBox) | [`fed8a78fb578`](https://github.com/HenricHuntsman/DragonBox/commit/fed8a78fb5789599776feb3349610b75d51ef3e8) | No push runs returned for this SHA |
| [Fedora-Pop-OSRemix](https://github.com/HenricHuntsman/Fedora-Pop-OSRemix) | [`2e4188b02841`](https://github.com/HenricHuntsman/Fedora-Pop-OSRemix/commit/2e4188b0284122ad14eec4f03beb8bf3ed41d6ce) | [Boot evidence collector](https://github.com/HenricHuntsman/Fedora-Pop-OSRemix/actions/runs/50556091715) — success; [Performance Monitoring & Baseline](https://github.com/HenricHuntsman/Fedora-Pop-OSRemix/actions/runs/50556091798) — success; [Fedora-Pop image builds and checks](https://github.com/HenricHuntsman/Fedora-Pop-OSRemix/actions/runs/50556091716) — success |
| [DragonNova-LLM](https://github.com/HenricHuntsman/DragonNova-LLM) | [`122206388682`](https://github.com/HenricHuntsman/DragonNova-LLM/commit/1222063886826d6c8d7a76e3f0c67d7fe0430c5b) | [Model Export Test](https://github.com/HenricHuntsman/DragonNova-LLM/actions/runs/50557513226) — success; [CPU Build & Test](https://github.com/HenricHuntsman/DragonNova-LLM/actions/runs/50557513177) — success; [CodeQL](https://github.com/HenricHuntsman/DragonNova-LLM/actions/runs/50557513234) — success; [OS Boot Test](https://github.com/HenricHuntsman/DragonNova-LLM/actions/runs/50557513182) — success; [CI](https://github.com/HenricHuntsman/DragonNova-LLM/actions/runs/50557513150) — success; [GPU Kernel Tests (SM120)](https://github.com/HenricHuntsman/DragonNova-LLM/actions/runs/50557513163) — cancelled |
| [dragonforge-code](https://github.com/HenricHuntsman/dragonforge-code) | [`50511ecf5130`](https://github.com/HenricHuntsman/dragonforge-code/commit/50511ecf5130def083e6c4db818fd2f3268c9964) | No push runs returned for this SHA |
| [mini-AGI](https://github.com/HenricHuntsman/mini-AGI) | [`a600c2a46810`](https://github.com/HenricHuntsman/mini-AGI/commit/a600c2a4681085179172418238850b1c25d496c2) | [Tests](https://github.com/HenricHuntsman/mini-AGI/actions/runs/44469850124) — success |
| [kBuild](https://github.com/HenricHuntsman/kBuild) | [`ea051b7ba7c8`](https://github.com/HenricHuntsman/kBuild/commit/ea051b7ba7c8777f4afb8cd1847f897e34ed721f) | No push runs returned for this SHA |
| [MacNativeGames](https://github.com/HenricHuntsman/MacNativeGames) | [`ea76733e18ac`](https://github.com/HenricHuntsman/MacNativeGames/commit/ea76733e18ac14919b2d11512e55b5a3cf3b4b29) | [Linux NativeAOT shader service protocol](https://github.com/HenricHuntsman/MacNativeGames/actions/runs/44476234811) — success; [Source regressions](https://github.com/HenricHuntsman/MacNativeGames/actions/runs/44476234832) — success |
| [HenricHuntsman](https://github.com/HenricHuntsman/HenricHuntsman) | [`f1dda12f9786`](https://github.com/HenricHuntsman/HenricHuntsman/commit/f1dda12f9786d00d5abae53998d75cf7333ef76a) | [Profile and catalogue checks](https://github.com/HenricHuntsman/HenricHuntsman/actions/runs/51867827893) — failure |
| [llm.asm](https://github.com/HenricHuntsman/llm.asm) | [`c4b1c98ae538`](https://github.com/HenricHuntsman/llm.asm/commit/c4b1c98ae53852c98eab94b06c1cccbf3635fe73) | No push runs returned for this SHA |

## What the job summaries establish

- Fedora-Pop: all three sampled workflows succeeded; four ISO build jobs (KDE, LTS, GNOME and Cinnamon), kickstart validation and boot evidence collector succeeded. Profiling suite, runner threshold checks and tagged release publication jobs skipped. No new hardware boot or release asserted.
- DragonNova-LLM: model export, CPU builds on Ubuntu 22.04/24.04, CodeQL, QEMU boot and CI workflows succeeded. SM120 syntax job succeeded but the actual SM120 kernel test job was cancelled. GPU execution and speed remain unverified for that commit.
- The owned mini-AGI repository's Python 3.11/3.14 test jobs succeeded for the sampled commit. This is not the separate historical fork's current status or proof of resumed training.
- MacNativeGames: Linux translator protocol and source regressions succeeded; no native macOS game launch inferred.
- Public profile catalogue job failed on the sampled commit. The job log download returned HTTP 404 and steps were unavailable. An exact-content local reproduction retrieved 18 files at that commit and independently verified their Git blob hashes, ran the original catalogue checker with local links, and ran it with a current public listing and fork-only membership metadata. Both returned 49 unique projects and 24 local file-link checks. The failed hosted run's cause remains unknown. The checker is not weakened or disabled.
- Public sample: 13 workflow runs, 29 successful jobs, 3 skipped, 1 cancelled, 1 failed (job summaries, not unit-test counts). Re-query later for newer commits; absence of a retrieved push run is not success or failure.

## Reproducible catalogue regression tests

Fourteen new offline synthetic-fixture tests passed locally, covering valid independent/fork rows, link existence and traversal, duplicate detection (case-insensitive), count mismatch, visibility and fork mismatch, description/upstream validation, and newest dated catalogue selection.

```bash
python3 -B -m unittest discover -s tools -p test_check_catalogue.py -v
python3 -B tools/check_catalogue.py
```

No external model service or actual hardware was exercised. Do not interpret this snapshot as a ranking, institutional sign-off, release certification, or live physical benchmark. The public [Christmas catalogue snapshot](CHRISTMAS-REFRESH-2026-12-26.md) remains unchanged.
