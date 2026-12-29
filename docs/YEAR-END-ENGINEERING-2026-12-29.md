# Public engineering and repository refresh — 29 December 2026 (AEDT)

[Profile](../README.md) · [Earlier topic-based catalogue and upstream credit](PUBLIC-REPOSITORIES-2026-12-20.md) · [Christmas live review](CHRISTMAS-LIVE-REVIEW-2026-12-26.md)

## 2027 readiness checkpoint

This is documentation and a metadata snapshot, not a new version of every project. The earlier publication/source commits, attribution and licenses are unchanged.

| Project | Evidence and outstanding work |
|---|---|
| [DragonHub Guardian](https://github.com/HenricHuntsman/DragonHub-Guardian/blob/bbc18c986eee36e46d6a12de5a484f14974ff80f/VERIFICATION-2026-12-29.md) | 89/89 offline fixtures passed in Debian; hosted run failed; native target checks open. |
| [DragonForge OS](https://github.com/HenricHuntsman/DragonForge-OS/blob/dc42064c1e3e3b22af78efa48dfcbec3a182aab6/VERIFICATION-2026-12-29.md) | 38/38 offline fixtures passed in Debian; hosted run failed; actual VM boot/persistence/update/rollback open. |
| [DragonSilicon](https://github.com/HenricHuntsman/DragonSilicon/blob/ea2ce69dae9675b375cf1979025f0f7717c9501f/docs/christmas-checkpoint-2026-12-26.md) | Historical scoped Alpha024 evidence; repeat complete compiler/engine/workflow suite including prior failures; separate Mac and Fedora checkpoints. |
| [Emberwing](https://github.com/HenricHuntsman/Emberwing/blob/d73893fef96a5ecef2a005940ed3872184efbad8/emberwing/Alpha012-Christmas-benchmark.md) | 10 historical reporting tests passed; matched live browser measurements still required. |
| [DragonNova-LLM](https://github.com/HenricHuntsman/DragonNova-LLM/blob/1222063886826d6c8d7a76e3f0c67d7fe0430c5b/VERIFICATION.md) | Historical host/CI evidence; 19 host harness checks; fresh real SM120 run remains open. No new speed claim. |
| [DragonBox](https://github.com/HenricHuntsman/DragonBox/blob/fed8a78fb5789599776feb3349610b75d51ef3e8/tools/recovery/2026-12-22-23/README.md) | Recovered helpers preserved; last recorded build failure remains open; no fresh VM launch or build result. |
| [Fedora-Pop](https://github.com/HenricHuntsman/Fedora-Pop-OSRemix/commit/2e4188b0284122ad14eec4f03beb8bf3ed41d6ce) | Boot-evidence tooling separates BIOS/UEFI and empty-disc capture; built ISO and physical boot require separate proof. |
| [DragonNova Studio](https://github.com/HenricHuntsman/DragonNova-Studio/commit/5d639baa632061ac67c818cb27abc1d10a8f8621) | Contribution/testing guidance; record selected backend and real inference vs skipped tests. |
| [dragonforge-code](https://github.com/HenricHuntsman/dragonforge-code/commit/50511ecf5130def083e6c4db818fd2f3268c9964) | Contribution/testing guidelines; live backend and build evidence must remain separate from shell fixtures. |

### Fresh contributor verification

The pinned 26 December MIT contributor trees were recovered and verified by Git blob and SHA-256 (25 Guardian + 17 DragonForge files). On 29 December an isolated Debian 13 workspace reproduced 11 + 78 Guardian and 38 DragonForge offline test passes with all three commands exiting 0. The separate reporting harness passed 25 tests; its tests are not included in the 127 contributor total. These are repeat fixture executions, not new unique tests. Hosted Actions [Guardian](https://github.com/HenricHuntsman/DragonHub-Guardian/actions/runs/51893581914) and [Forge](https://github.com/HenricHuntsman/DragonForge-OS/actions/runs/51893576906) still show failure without visible job steps; cause unknown. Fedora and Steam Deck native fixture runs remain unverified.

### Maintenance priorities

- First obtain non-root, source-pinned native fixture evidence; preserve existing installations and avoid stress tests.
- Reproduce pending compiler/engine, browser and virtual-machine checks against exact source revisions with unmasked exit codes.
- Maintain upstream attribution; do not infer hardware readiness from mocked, hosted or unrelated historical tests.

## Complete visible public catalogue (56 repositories)

Snapshot taken before the documentation refresh. Branch is the reported default branch; commit is the latest returned commit record, not an attestation of release freshness, upstream synchronization or successful CI. Previous topical descriptions and fork attribution are preserved in the earlier catalogue linked above.

| Repository | Default branch | Latest returned commit | Commit date (UTC) |
|---|---|---|---|
| [-https-SpidermanTotro.github.io-nebula-ultimate-](https://github.com/HenricHuntsman/-https-SpidermanTotro.github.io-nebula-ultimate-) | `main` | [`96c8afab441c`](https://github.com/HenricHuntsman/-https-SpidermanTotro.github.io-nebula-ultimate-/commit/96c8afab441cf402c2ae3eac1791f0401b993875) | 2026-12-19 |
| [4NXCI](https://github.com/HenricHuntsman/4NXCI) | `master` | [`3032831243ec`](https://github.com/HenricHuntsman/4NXCI/commit/3032831243ecf453b1b099b19678516412369de7) | 2026-11-19 |
| [AgentFoundry-instantly](https://github.com/HenricHuntsman/AgentFoundry-instantly) | `main` | [`ad45cd4c5e6b`](https://github.com/HenricHuntsman/AgentFoundry-instantly/commit/ad45cd4c5e6b885193be0950f94a324d30256ba4) | 2026-12-19 |
| [AgentFoundry-TrinityCore-Studio](https://github.com/HenricHuntsman/AgentFoundry-TrinityCore-Studio) | `main` | [`a099f306a8fd`](https://github.com/HenricHuntsman/AgentFoundry-TrinityCore-Studio/commit/a099f306a8fd58e1bc8ad5e815768cc981c525e9) | 2026-12-19 |
| [anomalyco-opencode-](https://github.com/HenricHuntsman/anomalyco-opencode-) | `dev` | [`a6d772910dee`](https://github.com/HenricHuntsman/anomalyco-opencode-/commit/a6d772910dee761363281627860f1b9c415b4ba5) | 2026-12-20 |
| [artcraft](https://github.com/HenricHuntsman/artcraft) | `main` | [`361ddcd5cde0`](https://github.com/HenricHuntsman/artcraft/commit/361ddcd5cde0f92a66c7272b9597211f13afc5fa) | 2026-11-19 |
| [azeroth-pilot-reloaded](https://github.com/HenricHuntsman/azeroth-pilot-reloaded) | `dev` | [`ced33f72c351`](https://github.com/HenricHuntsman/azeroth-pilot-reloaded/commit/ced33f72c35132116ea666eabdfa09ff59a2156e) | 2026-12-19 |
| [book-publish-forge](https://github.com/HenricHuntsman/book-publish-forge) | `main` | [`14d694e6e7d1`](https://github.com/HenricHuntsman/book-publish-forge/commit/14d694e6e7d1b32b9492a05120ebcb1ce341659e) | 2026-12-19 |
| [CivSwitch](https://github.com/HenricHuntsman/CivSwitch) | `main` | [`2465a68cb22c`](https://github.com/HenricHuntsman/CivSwitch/commit/2465a68cb22c38b11fb0b2205963641cad9809c1) | 2026-11-02 |
| [codex](https://github.com/HenricHuntsman/codex) | `main` | [`c0c43a839fdf`](https://github.com/HenricHuntsman/codex/commit/c0c43a839fdf45cc41df76c91a182ab12a6b464e) | 2026-11-19 |
| [continue](https://github.com/HenricHuntsman/continue) | `main` | [`6e52efcf4dca`](https://github.com/HenricHuntsman/continue/commit/6e52efcf4dcae162ecf3bd77ad251ff71d58936e) | 2026-11-19 |
| [cosmic-term](https://github.com/HenricHuntsman/cosmic-term) | `master` | [`92b3fb5451e2`](https://github.com/HenricHuntsman/cosmic-term/commit/92b3fb5451e28d27059c2adc5379b6aee420b8c9) | 2026-11-24 |
| [DragonBox](https://github.com/HenricHuntsman/DragonBox) | `main` | [`fed8a78fb578`](https://github.com/HenricHuntsman/DragonBox/commit/fed8a78fb5789599776feb3349610b75d51ef3e8) | 2026-12-23 |
| [dragonforge-code](https://github.com/HenricHuntsman/dragonforge-code) | `main` | [`50511ecf5130`](https://github.com/HenricHuntsman/dragonforge-code/commit/50511ecf5130def083e6c4db818fd2f3268c9964) | 2026-12-20 |
| [DragonForge-OS](https://github.com/HenricHuntsman/DragonForge-OS) | `main` | [`a9bb83e8911f`](https://github.com/HenricHuntsman/DragonForge-OS/commit/a9bb83e8911f775799cef48c1d0cf1c04dc0c25c) | 2026-12-26 |
| [DragonHub-Guardian](https://github.com/HenricHuntsman/DragonHub-Guardian) | `main` | [`c7211541ce5c`](https://github.com/HenricHuntsman/DragonHub-Guardian/commit/c7211541ce5c69a0cc30f96e6d1f460c3108c8b2) | 2026-12-26 |
| [DragonNova-LLM](https://github.com/HenricHuntsman/DragonNova-LLM) | `main` | [`122206388682`](https://github.com/HenricHuntsman/DragonNova-LLM/commit/1222063886826d6c8d7a76e3f0c67d7fe0430c5b) | 2026-12-20 |
| [DragonNova-Studio](https://github.com/HenricHuntsman/DragonNova-Studio) | `master` | [`5d639baa6320`](https://github.com/HenricHuntsman/DragonNova-Studio/commit/5d639baa632061ac67c818cb27abc1d10a8f8621) | 2026-12-20 |
| [DragonSilicon](https://github.com/HenricHuntsman/DragonSilicon) | `main` | [`ea2ce69dae96`](https://github.com/HenricHuntsman/DragonSilicon/commit/ea2ce69dae9675b375cf1979025f0f7717c9501f) | 2026-12-26 |
| [Emberwing](https://github.com/HenricHuntsman/Emberwing) | `main` | [`d73893fef96a`](https://github.com/HenricHuntsman/Emberwing/commit/d73893fef96a5ecef2a005940ed3872184efbad8) | 2026-12-26 |
| [Fedora-Pop-OSRemix](https://github.com/HenricHuntsman/Fedora-Pop-OSRemix) | `master` | [`2e4188b02841`](https://github.com/HenricHuntsman/Fedora-Pop-OSRemix/commit/2e4188b0284122ad14eec4f03beb8bf3ed41d6ce) | 2026-12-19 |
| [gemini-cli](https://github.com/HenricHuntsman/gemini-cli) | `main` | [`fb30a658f139`](https://github.com/HenricHuntsman/gemini-cli/commit/fb30a658f139338720af8ec2bed047c2352c9b12) | 2026-12-19 |
| [HenricHuntsman](https://github.com/HenricHuntsman/HenricHuntsman) | `main` | [`2e224139849b`](https://github.com/HenricHuntsman/HenricHuntsman/commit/2e224139849b32aa0e55220e7a64b7fbfffbdaeb) | 2026-12-26 |
| [https-github.com-SpidermanTotro-genspark-os](https://github.com/HenricHuntsman/https-github.com-SpidermanTotro-genspark-os) | `main` | [`0a32082edfe4`](https://github.com/HenricHuntsman/https-github.com-SpidermanTotro-genspark-os/commit/0a32082edfe459259205d55e8e1ada6072f79038) | 2026-12-19 |
| [Jetdroid-reborm](https://github.com/HenricHuntsman/Jetdroid-reborm) | `main` | [`01da938b30fa`](https://github.com/HenricHuntsman/Jetdroid-reborm/commit/01da938b30fab8084737ace7e57faf7c3685cc17) | 2026-12-19 |
| [kBuild](https://github.com/HenricHuntsman/kBuild) | `main` | [`ea051b7ba7c8`](https://github.com/HenricHuntsman/kBuild/commit/ea051b7ba7c8777f4afb8cd1847f897e34ed721f) | 2026-12-22 |
| [kilo](https://github.com/HenricHuntsman/kilo) | `main` | [`6f08110d4dcc`](https://github.com/HenricHuntsman/kilo/commit/6f08110d4dcc36200c084a7b4134ec040cedfd61) | 2026-02-22 |
| [kilocode](https://github.com/HenricHuntsman/kilocode) | `main` | [`807d4cd1067c`](https://github.com/HenricHuntsman/kilocode/commit/807d4cd1067cfb2c8e89a15973553399e587c77e) | 2026-12-20 |
| [kilocode-legacy](https://github.com/HenricHuntsman/kilocode-legacy) | `main` | [`9993058e8fde`](https://github.com/HenricHuntsman/kilocode-legacy/commit/9993058e8fdec3a20035091b329199a192c88448) | 2026-12-20 |
| [Kimi-K2](https://github.com/HenricHuntsman/Kimi-K2) | `main` | [`f26d82707f3b`](https://github.com/HenricHuntsman/Kimi-K2/commit/f26d82707f3b4977d693a15335bb8a9c34b0c11e) | 2026-11-19 |
| [LisaAI-DatingApp](https://github.com/HenricHuntsman/LisaAI-DatingApp) | `main` | [`eb1cbc212f85`](https://github.com/HenricHuntsman/LisaAI-DatingApp/commit/eb1cbc212f8500b9aa5c8369542534d58c3630f8) | 2026-11-19 |
| [llm.asm](https://github.com/HenricHuntsman/llm.asm) | `main` | [`c4b1c98ae538`](https://github.com/HenricHuntsman/llm.asm/commit/c4b1c98ae53852c98eab94b06c1cccbf3635fe73) | 2026-12-19 |
| [LLM4Decompile](https://github.com/HenricHuntsman/LLM4Decompile) | `main` | [`20880406f08d`](https://github.com/HenricHuntsman/LLM4Decompile/commit/20880406f08d474ef7fd8351e07edc1d23cec62e) | 2026-11-19 |
| [MacNativeGames](https://github.com/HenricHuntsman/MacNativeGames) | `main` | [`ea76733e18ac`](https://github.com/HenricHuntsman/MacNativeGames/commit/ea76733e18ac14919b2d11512e55b5a3cf3b4b29) | 2026-11-19 |
| [mini-AGI](https://github.com/HenricHuntsman/mini-AGI) | `main` | [`a600c2a46810`](https://github.com/HenricHuntsman/mini-AGI/commit/a600c2a4681085179172418238850b1c25d496c2) | 2026-11-19 |
| [NebulaUltimate](https://github.com/HenricHuntsman/NebulaUltimate) | `main` | [`5600c259af34`](https://github.com/HenricHuntsman/NebulaUltimate/commit/5600c259af34ddd6f95718920618a200498c1518) | 2026-12-19 |
| [Nexus](https://github.com/HenricHuntsman/Nexus) | `main` | [`c4bc76335a31`](https://github.com/HenricHuntsman/Nexus/commit/c4bc76335a31c7266186c552174f8f58c5087f6f) | 2026-11-28 |
| [nvm](https://github.com/HenricHuntsman/nvm) | `master` | [`cd228f15c07c`](https://github.com/HenricHuntsman/nvm/commit/cd228f15c07c57f81752ff5625007b835ac255d3) | 2026-11-19 |
| [nxdumptool](https://github.com/HenricHuntsman/nxdumptool) | `rewrite` | [`e65d31d2d469`](https://github.com/HenricHuntsman/nxdumptool/commit/e65d31d2d4696ee775aa87a418cffe79d49ff7da) | 2026-11-19 |
| [opencode](https://github.com/HenricHuntsman/opencode) | `main` | [`8e46b1642223`](https://github.com/HenricHuntsman/opencode/commit/8e46b16422238c6b4761973fedd0bc58a1a4b97f) | 2026-11-19 |
| [QuestMaster-Pro](https://github.com/HenricHuntsman/QuestMaster-Pro) | `main` | [`df0d777da05f`](https://github.com/HenricHuntsman/QuestMaster-Pro/commit/df0d777da05f67039cb1d2d754212d8259019e24) | 2026-12-19 |
| [QuestMasterPro](https://github.com/HenricHuntsman/QuestMasterPro) | `main` | [`de1b47883fc9`](https://github.com/HenricHuntsman/QuestMasterPro/commit/de1b47883fc9813ef0a052357a1c774438bc0b3d) | 2026-11-19 |
| [rabbit-foundry](https://github.com/HenricHuntsman/rabbit-foundry) | `main` | [`d49ae73f6543`](https://github.com/HenricHuntsman/rabbit-foundry/commit/d49ae73f6543863df67a84b101119474684e1e9d) | 2026-12-19 |
| [rea](https://github.com/HenricHuntsman/rea) | `main` | [`f297cfdf7c2e`](https://github.com/HenricHuntsman/rea/commit/f297cfdf7c2e4605e32f5fb084d102d7c6dc8236) | 2026-11-19 |
| [repo-manager-ultimate](https://github.com/HenricHuntsman/repo-manager-ultimate) | `main` | [`6f696ba441cd`](https://github.com/HenricHuntsman/repo-manager-ultimate/commit/6f696ba441cde00b331e343ad9070a8565118141) | 2026-12-19 |
| [rufus](https://github.com/HenricHuntsman/rufus) | `master` | [`e1eefa7817b0`](https://github.com/HenricHuntsman/rufus/commit/e1eefa7817b011211a9dfec3c1ffc0df06712caa) | 2026-12-08 |
| [sapphire](https://github.com/HenricHuntsman/sapphire) | `main` | [`663a944b0e55`](https://github.com/HenricHuntsman/sapphire/commit/663a944b0e557f7998a0f2ee9b34bf4a2352e872) | 2026-11-07 |
| [skai_ap](https://github.com/HenricHuntsman/skai_ap) | `main` | [`8904d6b0ec96`](https://github.com/HenricHuntsman/skai_ap/commit/8904d6b0ec96c7368c92e2dcbf7e99fe725ad536) | 2026-12-19 |
| [skorpion_os](https://github.com/HenricHuntsman/skorpion_os) | `main` | [`e24616de79cf`](https://github.com/HenricHuntsman/skorpion_os/commit/e24616de79cfb5941b9287e9ebe4534baa45a7b5) | 2026-08-30 |
| [totk-pc-recomp](https://github.com/HenricHuntsman/totk-pc-recomp) | `main` | [`101132a6c8d9`](https://github.com/HenricHuntsman/totk-pc-recomp/commit/101132a6c8d9654c88838c57b934b4b79636ea90) | 2026-11-04 |
| [Trinity-Studio-Architecture](https://github.com/HenricHuntsman/Trinity-Studio-Architecture) | `main` | [`67f9416982f7`](https://github.com/HenricHuntsman/Trinity-Studio-Architecture/commit/67f9416982f7aa60bbe87350faa9590e94812895) | 2026-11-19 |
| [TrinityCore](https://github.com/HenricHuntsman/TrinityCore) | `master` | [`34a1ac769c99`](https://github.com/HenricHuntsman/TrinityCore/commit/34a1ac769c994bea9f32b9380f03ce11f9778208) | 2026-11-19 |
| [virtualbox](https://github.com/HenricHuntsman/virtualbox) | `main` | [`9bdaee977652`](https://github.com/HenricHuntsman/virtualbox/commit/9bdaee97765206d907d6cc9268161ea33eeee003) | 2026-12-15 |
| [Vitruvian](https://github.com/HenricHuntsman/Vitruvian) | `master` | [`1e7b29505f24`](https://github.com/HenricHuntsman/Vitruvian/commit/1e7b29505f243d4ce53ad93c0e13f41ef272530d) | 2026-12-20 |
| [wordcraft](https://github.com/HenricHuntsman/wordcraft) | `main` | [`e6ee0d7eb3a5`](https://github.com/HenricHuntsman/wordcraft/commit/e6ee0d7eb3a5b567d751d8bbe364c97641f90810) | 2026-11-19 |
| [XenonRecomp](https://github.com/HenricHuntsman/XenonRecomp) | `main` | [`968df9ce47a4`](https://github.com/HenricHuntsman/XenonRecomp/commit/968df9ce47a45c18b79e7fa8376889745c550aa9) | 2026-11-19 |
