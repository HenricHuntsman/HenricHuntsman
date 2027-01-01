![Henric — Build, Test, Explore](assets/profile-banner.svg)

# Henric Huntsman · 2027

I’m a developer in Australia building local AI tools and experimenting with Linux systems. I work on both ends of the stack, from the assembly instructions that run a language model to the terminal where you chat with it.

**[2027 public project catalogue](docs/PUBLIC-REPOSITORIES-2027-01-01.md)** · [2026 year-end readiness](docs/YEAR-END-ENGINEERING-2026-12-29.md) · [Topic-based catalogue (20 December)](docs/PUBLIC-REPOSITORIES-2026-12-20.md) · **[Activity and changed files](docs/ACTIVITY-CHECK-2026-12-20.md)** · [GitHub repositories](https://github.com/HenricHuntsman?tab=repositories)

## Explore DragonHub

| Destination | What you can explore |
| --- | --- |
| [DragonHub landing page](https://repoforge-dashboard.vercel.app/dragonhub.html) | Engineering milestones, development evidence and public repository browsing. |
| [RepoForge dashboard](https://repoforge-dashboard.vercel.app/) | Search and compare repositories, inspect CI and plan safe maintenance. |
| [Development downloads](https://repoforge-dashboard.vercel.app/downloads.html) | GitHub source deployment records, temporary build artifacts and package qualification evidence. |
| [2027 public repository catalogue](docs/PUBLIC-REPOSITORIES-2027-01-01.md) | Dated projects and upstream attribution, with scope and maturity kept explicit. |

The [2027 website source refresh](https://github.com/HenricHuntsman/repo-manager-ultimate/pull/23) and [Alpha004 website refresh](https://github.com/HenricHuntsman/repo-manager-ultimate/pull/25) are now live. Alpha004 adds original DragonHub branding, development downloads, search and sharing metadata, security headers, keyboard navigation and mobile qualification. The [CI](https://github.com/HenricHuntsman/repo-manager-ultimate/actions/runs/53164965756), [website build](https://github.com/HenricHuntsman/repo-manager-ultimate/actions/runs/53164965759) and [Linux package/browser qualification](https://github.com/HenricHuntsman/repo-manager-ultimate/actions/runs/53164961097) passed on the verified candidate; local npm audit found zero vulnerabilities and 43 web / 22 Python tests passed. The production site and its download, metadata and icon paths returned HTTP 200 after deployment. Artifacts expire; listed development packages are not a native-device acceptance claim.

## 2027 engineering programme

**Local AI · Linux and virtualisation · Developer tools · Evidence-first delivery**

The 2027 programme starts with test-gated development deployments, repeatable builds and explicit verification boundaries. The [public catalogue](docs/PUBLIC-REPOSITORIES-2027-01-01.md) records 57 public repositories with upstream attribution preserved.

| Project | Verified development evidence | Next gate |
| --- | --- | --- |
| [Guardian](https://github.com/HenricHuntsman/DragonHub-Guardian) | [Hosted fixture tests and source deployment](https://github.com/HenricHuntsman/DragonHub-Guardian/actions/runs/53156937318); downloaded archive checksum passed on Fedora. [Dev history](https://github.com/HenricHuntsman/DragonHub-Guardian/deployments/dev). | Native hardware diagnosis and service behaviour remain open. |
| [DragonForge OS](https://github.com/HenricHuntsman/DragonForge-OS) | [Hosted fixture tests and source deployment](https://github.com/HenricHuntsman/DragonForge-OS/actions/runs/53157587455); downloaded archive checksum passed on Fedora. [Dev history](https://github.com/HenricHuntsman/DragonForge-OS/deployments/dev). | Bootable image, native VM persistence and rollback evidence remain open. |
| [DragonNova LLM](https://github.com/HenricHuntsman/DragonNova-LLM) | [Binary deployment candidate PR](https://github.com/HenricHuntsman/DragonNova-LLM/pull/5). | Review hosted CPU builds and first binary deployment; native GPU validation remains separate. |

Guardian (89) and DragonForge (38) repeated 127 offline fixture tests on Fedora with zero failures. These are repeat test executions, not 127 newly created tests. Development deployments package source snapshots, not production installs or bootable images.

## Selected projects

| Project | What it does | Where to start |
| --- | --- | --- |
| [DragonNova-LLM](https://github.com/HenricHuntsman/DragonNova-LLM) | Runs Qwen inference in x86-64 assembly and explores NVIDIA GPU kernels. | [Verification notes](https://github.com/HenricHuntsman/DragonNova-LLM/blob/main/VERIFICATION.md) |
| [DragonNova Studio](https://github.com/HenricHuntsman/DragonNova-Studio) | Brings native inference and Ollama into one Linux terminal interface. | [Usage guide](https://github.com/HenricHuntsman/DragonNova-Studio/blob/master/USAGE.md) |
| [Fedora-Pop](https://github.com/HenricHuntsman/Fedora-Pop-OSRemix) | Builds Fedora desktop images with Pop!_OS styling. | [Build workflows](https://github.com/HenricHuntsman/Fedora-Pop-OSRemix/actions) |
| [Greenlight](https://github.com/HenricHuntsman/mini-AGI) | Investigates how a model resumes learning after a checkpoint in a fork of mini-AGI. | [Tests](https://github.com/HenricHuntsman/mini-AGI/tree/main/tests) |
| [RepoForge](https://github.com/HenricHuntsman/repo-manager-ultimate) | Tracks repository health, build results and maintenance work. | [Dashboard guide](https://github.com/HenricHuntsman/repo-manager-ultimate#readme) |
| [Nexus (VitruvianOS)](https://github.com/HenricHuntsman/Nexus) | Linux kernel modules bridging BeOS/Haiku userspace APIs. | [Upstream project](https://github.com/VitruvianOS/Vitruvian) |
| [DragonHub Guardian](https://github.com/HenricHuntsman/DragonHub-Guardian) | Offline Linux crash-evidence research; source deployment verified, hardware diagnosis unverified. | [Fixture verification](https://github.com/HenricHuntsman/DragonHub-Guardian/blob/bbc18c986eee36e46d6a12de5a484f14974ff80f/VERIFICATION-2026-12-29.md) |
| [DragonForge OS](https://github.com/HenricHuntsman/DragonForge-OS) | VM persistence and signed metadata update research; fixture-tested source deployment verified. | [Fixture verification](https://github.com/HenricHuntsman/DragonForge-OS/blob/dc42064c1e3e3b22af78efa48dfcbec3a182aab6/VERIFICATION-2026-12-29.md) |

## Project status

I keep project maturity explicit so experiments are not presented as finished products.

- **Verified** — the linked build or test evidence passed for the stated commit and environment.
- **Active development** — currently being built, debugged or extended; interfaces may change.
- **Recovery / revival** — older work is being reconstructed and understood before redesign.
- **Research** — exploratory engineering where results are recorded, but production readiness is not implied.
- **Hardware validation open** — CI or emulation has passed, but the relevant physical-device test is still outstanding.

DragonNova, Fedora-Pop and Greenlight remain active engineering work; individual verification claims are linked to their test evidence below.

## Build and test results

These runs show what passed on the linked commits. GitHub stores build artifacts for a limited time.

| Project | What the run checked |
| --- | --- |
| [Vitruvian](https://github.com/HenricHuntsman/Vitruvian/actions/runs/50499972735) | Built and uploaded the ISO and Debian packages. A hardware boot test is still open. |
| [DragonNova-LLM](https://github.com/HenricHuntsman/DragonNova-LLM/actions/runs/50548144391) | Booted the assembly kernel in QEMU and checked Qwen3-0.6B generation. [Three quantisation formats](https://github.com/HenricHuntsman/DragonNova-LLM/actions/runs/50548144379) passed smoke tests. |
| [DragonNova Studio](https://github.com/HenricHuntsman/DragonNova-Studio/actions/runs/50548414772) | Passed 13 interface tests and checked installation and removal. Native inference was skipped because this test environment lacked the engine or weights. |
| [RepoForge](https://github.com/HenricHuntsman/repo-manager-ultimate/actions/runs/50499862156) | Qualified Linux packages. The [updated dashboard](https://github.com/HenricHuntsman/repo-manager-ultimate/actions/runs/50547559617) passed 37 web and 17 Python tests. |
| [QuestMaster Pro](https://github.com/HenricHuntsman/QuestMaster-Pro/actions/runs/50501547627) | Checked Lua syntax, add-on manifests and startup behaviour. |

## December updates

**[Year-end engineering refresh · 29 December 2026](docs/YEAR-END-ENGINEERING-2026-12-29.md)** — 56 public repository records and refreshed verification boundaries. Guardian and DragonForge reproduced 127 offline fixture passes in a Debian workspace; hosted failures and native target checks remain separate.

**[Christmas engineering refresh · 26 December 2026](docs/CHRISTMAS-REFRESH-2026-12-26.md)** — updated public repository snapshot, active research milestones, and remaining validation gates. See the [DragonSilicon checkpoint](https://github.com/HenricHuntsman/DragonSilicon/blob/main/docs/christmas-checkpoint-2026-12-26.md) and [Emberwing benchmark checkpoint](https://github.com/HenricHuntsman/Emberwing/blob/main/emberwing/Alpha012-Christmas-benchmark.md). Local experimental results are not new CI or release claims.

**[Live GitHub review · 26 December 2026](docs/CHRISTMAS-LIVE-REVIEW-2026-12-26.md)** — current sampled public commits, workflow results, skipped/cancelled jobs and reproducible catalogue checks.

The [November and December calendar](docs/ACTIVITY-CHECK-2026-12-20.md#daily-activity) groups work by Melbourne date. For a closer look, browse the [changed files](docs/ACTIVITY-CHECK-2026-12-20.md#changed-files-since-9-december) or open the [repository index](docs/ACTIVITY-CHECK-2026-12-20.md#repository-files) to see the latest commit and README for each listed project.

## Inside the lab

My main tools are assembly, C/C++, Python, TypeScript, QEMU and Ollama. I test on Linux with an AMD Ryzen processor and an NVIDIA RTX 5060 Ti.

A question behind DragonNova is how much of a language model I can run locally and inspect directly. The [engine logs](https://github.com/HenricHuntsman/DragonNova-LLM/blob/main/UPSTREAM_EVIDENCE.md) record individual experiments. When comparing results, check the model, hardware and backend used for each run.

I also work on [quest navigation](https://github.com/HenricHuntsman/QuestMaster-Pro), [publishing tools](https://github.com/HenricHuntsman/book-publish-forge) and [local coding assistants](https://github.com/HenricHuntsman/rabbit-foundry). The catalogue credits upstream projects and groups early proposals and archives separately.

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
- [9 December catalogue](docs/PUBLIC-REPOSITORIES-2026-12-09.md)
- [Historical project catalogue](docs/PROJECT-CATALOGUE.md)
- [November profile](docs/PROFILE-SNAPSHOT-2026-11-19.md)
- [DragonSilicon translation research](https://github.com/HenricHuntsman/DragonSilicon/pull/2)

</details>
