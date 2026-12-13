<div align="center">

![Henric — Build, Test, Explore](assets/profile-banner.svg)

# Henric Huntsman

**Australian developer · Native AI · Linux systems · ARM64 research**

[DragonHub](https://repoforge-dashboard.vercel.app/dragonhub.html) · [Repositories](https://github.com/HenricHuntsman?tab=repositories) · [DragonNova-LLM](https://github.com/HenricHuntsman/DragonNova-LLM) · [DragonNova Studio](https://github.com/HenricHuntsman/DragonNova-Studio)

</div>

I build and investigate local-first software, from assembly inference engines and Linux systems to developer tools and creative applications. My focus is understanding how software works, testing it on real hardware, and making it practical to use without mandatory cloud services.

## Featured engineering — December 2026

| Project | Focus | Status |
| --- | --- | --- |
| [DragonSilicon](https://github.com/HenricHuntsman/DragonSilicon) | Independent Stela continuation: ARM64-to-x86-64 translation and experimental UEFI | Alpha 003 research; 483 reported native library tests passed, boot unverified |
| [DragonNova-LLM](https://github.com/HenricHuntsman/DragonNova-LLM) | Native x86-64 assembly inference, experimental Blackwell SM120 PTX, bare-metal CPU OS and training | Experimental; recorded local tests |
| [DragonNova Studio](https://github.com/HenricHuntsman/DragonNova-Studio) | Installable Linux AI terminal application with CPU, GPU and Ollama backends | v2.1 development preview |
| [llm.asm research fork](https://github.com/HenricHuntsman/llm.asm) | Upstream assembly engine research and comparison | Upstream-derived |
| [DragonForge Code](https://github.com/HenricHuntsman/dragonforge-code) | Local coding workspace and OpenCode launcher | Development |
| [Greenlight / mini-AGI](https://github.com/HenricHuntsman/mini-AGI) | Continual learning, checkpoint and resume reliability | Research |

Broader DragonHub research also includes DragonNova Linux, DragonBridge ARM64 execution, DragonDroid Android architecture and safe binary inspection. These are ongoing workstreams, not claims of production-ready releases.

## DragonSilicon revival — 9 December 2026

The recovered Stela fork is now DragonSilicon. Native ARM64 macOS development logs report successful compiler, engine and CLI debug builds, and 115 format plus 368 loader tests passing (10 ignored). Compiler and engine test compilation remain blocked on the reference host; the full x86-64 UEFI build and boot are not yet verified. [Alpha 003 draft research](https://github.com/HenricHuntsman/DragonSilicon/pull/2) · [OverSeen audit](https://github.com/HenricHuntsman/DragonSilicon/blob/research/dragon-silicon-alpha-003/docs/dragon-silicon/OVERSEEN-002.md).

## Linux and local AI work in review

I’m testing [live image builds for DragonNova Linux](https://github.com/HenricHuntsman/Fedora-Pop-OSRemix) and tracking [QEMU boot checks](https://github.com/HenricHuntsman/DragonNova-LLM/pull/2). The [Windows Ollama benchmark script](https://github.com/HenricHuntsman/DragonNova-LLM/pull/3) is awaiting hardware validation.

## Native AI research

December development records document:

- Qwen3-0.6B CPU inference: approximately 62 tokens/s on the reference Ryzen machine.
- Experimental SM120 GPU inference: 11 kernel checks reported passing, with text generation around 6.7 tokens/s.
- Numerical math and Q4 tests, BIOS-mode QEMU boot and Mini-GPT checkpoint/resume tests reported passing.
- Studio: six development tests reported passing, local chat, diagnostics and JSON output.

These are recorded development results, not independently certified benchmarks. Different models and backends are not directly comparable. UEFI graphical boot, GPU optimisation, ARM64 integration and wider compatibility remain research priorities.

[Engine verification](https://github.com/HenricHuntsman/DragonNova-LLM/blob/main/VERIFICATION.md) · [Terminal evidence](https://github.com/HenricHuntsman/DragonNova-LLM/blob/main/UPSTREAM_EVIDENCE.md) · [Studio documentation](https://github.com/HenricHuntsman/DragonNova-Studio)

## Development tools

[OpenCode](https://github.com/HenricHuntsman/opencode) · [Rabbit Code](https://github.com/HenricHuntsman/rabbit-foundry) · [Kilo Code](https://github.com/HenricHuntsman/kilocode) · [Kilo legacy](https://github.com/HenricHuntsman/kilocode-legacy) · [Huntsman Repo Manager](https://github.com/HenricHuntsman/repo-manager-ultimate) · [AgentFoundry](https://github.com/HenricHuntsman/AgentFoundry-instantly)

## Games, graphics and creative projects

| Area | Projects |
| --- | --- |
| Game tooling | [QuestMaster Pro](https://github.com/HenricHuntsman/QuestMaster-Pro), [Azeroth Pilot Reloaded](https://github.com/HenricHuntsman/azeroth-pilot-reloaded), [TrinityCore](https://github.com/HenricHuntsman/TrinityCore) |
| Systems research | [XenonRecomp](https://github.com/HenricHuntsman/XenonRecomp), [MacNativeGames](https://github.com/HenricHuntsman/MacNativeGames), [DragonSilicon](https://github.com/HenricHuntsman/DragonSilicon), [Nexus](https://github.com/HenricHuntsman/Nexus) |
| Creative software | [Book Publish Forge](https://github.com/HenricHuntsman/book-publish-forge), [Wordcraft](https://github.com/HenricHuntsman/wordcraft), [Artcraft](https://github.com/HenricHuntsman/artcraft) |

## Development environment

![Linux](https://img.shields.io/badge/Linux-333?logo=linux&logoColor=white)
![Assembly](https://img.shields.io/badge/x86--64-NASM-555)
![C++](https://img.shields.io/badge/C%2B%2B-00599C?logo=cplusplus)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![NVIDIA](https://img.shields.io/badge/NVIDIA-Blackwell-76B900?logo=nvidia&logoColor=white)

Reference workstation: Pop!_OS, AMD Ryzen 5 5600XT, 64 GB RAM and RTX 5060 Ti 16 GB. I work with native assembly, C/C++, Python, Linux tooling, Git, QEMU and local Ollama models.

## Engineering principles

- Local-first computing and user control.
- Reproducible tests and honest performance measurements.
- Preserve upstream attribution, licence notices and project history.
- Keep experimental research separate from stable software.
- No claim of a successful build without supporting evidence.

## Repository index and history

[**14 December public repository index — 49 repositories**](docs/PUBLIC-REPOSITORIES-2026-12-14.md) · [9 December index](docs/PUBLIC-REPOSITORIES-2026-12-09.md) · [Historical project catalogue](docs/PROJECT-CATALOGUE.md) · [November profile archive](docs/PROFILE-SNAPSHOT-2026-11-19.md)

<details>
<summary>Earlier engineering reports and preserved work</summary>

- [19 November activity and CI evidence](docs/ACTIVITY-CHECK-2026-11-19.md)
- [2 November activity snapshot](docs/ACTIVITY-CHECK-2026-11-02.md)
- [19 October history](docs/ACTIVITY-CHECK-2026-10-19.md)
- [Program maturity assessment](docs/PROGRAM-MATURITY-2026-11-01.md)
- [Recovery board](docs/RECOVERY-BOARD-2026-10-18.md)
- [Linux projects and revival milestones](docs/linux/README.md)
- [Migration history](docs/HENRICHUNTSMAN-MIGRATION.md)
- [Early prototypes](archive/README.md)
- [Development-hours tracker](tools/dev-hours/README.md)

</details>

Repositories include original work, experimental derivatives, community forks and reference material. Consult each repository's own licence, credits, tests and releases.

---

*Updated 14 December 2026 · Australia/Melbourne*
