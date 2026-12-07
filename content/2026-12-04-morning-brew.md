---
date: 2026-12-04
slug: 2026-12-04-morning-brew
tags: Practice Questions, Networking, Cisco Certification, Boson ExSim-Max, CCNA, Linux, Offline Documentation, Terminal Tools, Documentation Search, Wikiman, AI Code Review, Software Patching, Security Vulnerabilities, Server Security
---

Morning Brew for 2026-12-04: 45 items written from 49 hoarded bookmarks and feeds, 4 dropped after a failed retry.

### RSS

## 1. 3 CCNA Questions Most People Get Wrong, by NetworkChuck
![](https://i.ytimg.com/vi/CQKLEqgf9GQ/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/CQKLEqgf9GQ · **Karakeep:** `xrkh77iahwmor4wjv1djekdr`

**In short:** A sponsored short about three CCNA questions and Boson's ExSim Max practice exam. I read it as exam prep, not something I would run.

**Key points:**
- Three CCNA questions are covered: enabling SSH, fastest link, and BPDU guard port state
- SSH starts when crypto key generate RSA creates the keys, not just transport input SSH
- T3 is fastest at about 45 megabits, E3 about 34 megabits
- BPDU guard puts the port in error disabled state
- Questions come from Boson ExSim Max
- ExSim Max is 25% off through December 11th

**Details:** NetworkChuck walks through three common CCNA misses. For SSH, transport input SSH only allows it; the keys from crypto key generate RSA are what turn it on. For link speeds, T3 at about 45 megabits beats E3 at about 34 megabits. For BPDU guard, the port goes error disabled, not a simple shutdown. The short is sponsored by Boson and points to ExSim Max, which explains wrong answers and is 25% off through December 11th. I would say it is useful only if you are studying for the CCNA.

**For my projects:** Nothing for my projects, exam prep content, not software I could run, so nothing in my projects needs it.

## 2. Wikiman - offline documentation search engine - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2021/11/7141762.jpg)
**Project:** [wikiman](https://github.com/filiparag/wikiman)
**Source:** https://www.linuxlinks.com/wikiman-offline-documentation-search-engine/ · **Karakeep:** `upggvbspi369wtm1dk8lsclw`

**In short:** Wikiman is a terminal tool that pulls man pages, ArchWiki, Gentoo Wiki, FreeBSD docs, tldr and DevDocs into one searchable offline index. I would say it is quite good job for a shell script, but it is not a docs server.

**Key points:**
- Offline documentation search engine written in Shell under the MIT licence
- Developer: Filip Parag, hosted at github.com/filiparag/wikiman
- Searches locally installed man pages by default; extra collections downloadable
- Interactive fuzzy filtering via fzf, document previews in terminal, w3m HTML viewer
- Raw search output for scripting, custom sources via an extensible module system
- Runs on Linux and FreeBSD; keyboard completion for Bash, Fish and Zsh

**Details:** Wikiman is a single terminal interface over several documentation sources at once. By default it searches the man pages already installed on the machine, and you can pull in more: ArchWiki, Gentoo Wiki, FreeBSD documentation, tldr pages, and DevDocs collections organised into individual books. Search is full text, with partial matching of man page names and descriptions, an AND operator, fuzzy filtering through fzf, title only quick mode, and filtering by source and language. Previews render in the terminal and HTML goes through w3m by default. It also exposes raw output for piping into scripts, supports user and system config files, and takes custom sources through its module system. It is MIT licensed and runs on Linux and FreeBSD, so it is a real candidate for a homelab box.

The honest caveat is that it is a shell tool, not a service. There is no daemon, no HTTP API and no index that other machines query. That makes it a personal lookup tool rather than a shared docs backend.

**For my projects:**
- homelab-2nd: sit next to docs-mcp as a local terminal lookup for man pages, ArchWiki and DevDocs on the cluster boxes. Would fit if no daemon or HTTP API, so it cannot serve the shared docs index or other machines.

**Spark (agent-fleet):** the Hermes gateway profiles could shell out to Wikiman for offline man-page lookups before answering from memory

## 3. Java, nginx, Ruby and PHP All Broke in the Same Week, by Better Stack
![](https://i.ytimg.com/vi/6M0O70FsEl8/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/6M0O70FsEl8 · **Karakeep:** `cz1stwf4ihccn496ljf67q4a`

**In short:** A short video noting that Java, nginx, Ruby and PHP all patched unauthenticated takeover bugs within three days in November, with AI now finding and weaponising flaws at scale. No tool to run here, just a reminder that patching matters.

**Key points:**
- Java, nginx, Ruby and PHP all shipped fixes for unauthenticated takeover bugs within three days in November
- nginx runs about 30% of all websites
- More vulnerabilities were published this year than the previous two years combined
- Java's bug was turned into a working attack by AI in about three hours for less than $200
- PHP's bug had been in the code since 2001
- One tool the video names published 69 vulnerabilities this year, up from nine last year

**Details:** The video's point is that AI has changed both sides of the bug hunt. Fuzzing, which Google has run on its own open source since 2016, throws random input at programs and waits for a crash. An AI model reads the code instead, more like a reviewer, and works out an input that breaks an assumption. Anthropic says one of its models found a 16-year-old bug in FFmpeg that every fuzzer and human had missed. Turning a crash into a working attack used to be slow and careful work; now AI does it at a scale no human could. The maintainers of the tool with 69 advisories say the junk reports have gone and the problem is now a high volume of good ones.

For my homelab this is mostly a prompt to keep patching. Nothing to install, no service to swap out. The useful takeaway is that my k3s cluster, OMV box and exposed Cloudflare Tunnels sit in the blast radius of exactly these kinds of flaws, so update cadence and restore tests matter more than they did a year ago.

**For my projects:** Nothing for my projects, no software to run; it is a patching reminder, not a service to install.

**Spark (homelab-2nd):** host-watch could grow a patch-lag check that flags when a CVE lands for nginx, PHP or Java before the OMV box and k3s nodes have actually updated

## 4. bTox - cross-platform Tox messaging client - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2018/06/male-operator-staff-with-team-working-call-center.jpg)
**Project:** [bTox](https://github.com/TokTok/bTox)
**Source:** https://www.linuxlinks.com/btox-cross-platform-tox-messaging-client/ · **Karakeep:** `kifgazn2yscq3tv9zgs1ztlj`

**In short:** bTox is a free cross-platform client for the Tox peer-to-peer messaging protocol, built by the TokTok project in Dart. It does encrypted chat, calls and file transfers with no central server, but it is a desktop client with nothing to run in the cluster.

**Key points:**
- Tox peer-to-peer protocol: encrypted messages, audio and video calls, file transfers, no central server
- Built by the TokTok project, written in Dart, licensed under GNU GPL v3.0
- Runs on Linux, macOS and Windows
- Device pairing and synchronisation between linked accounts, passphrase-encrypted backups
- Connection config covers UDP, IPv6, local discovery and proxy settings

**Details:** bTox is a messaging client for the Tox peer-to-peer protocol. Tox is the decentralised messaging thing, encrypted end to end with no central server, and bTox wraps it in a Material Design interface that runs on Linux, macOS and Windows. The TokTok project builds it, it is written in Dart, and it is GPL v3.0.

It covers the basics: one to one and group chats, audio and video calls, file transfers with configurable auto-accept by size, conversation history, device pairing and sync between linked accounts, plus passphrase-encrypted backups of exported account data. Connection settings cover UDP, IPv6, local discovery and proxies, and multiple profiles with independent identities are supported.

I would say it is a fine client for a protocol that never really caught on. Tox lost the decentralised messaging race to Matrix a long time ago, so this is more a curiosity than a tool I would deploy. It is a desktop client, not server software, so there is nothing to run in the cluster. No fit for my projects. So yeah, that's that.

**For my projects:** Nothing for my projects, a Tox desktop client with no server role, so nothing replaces Mattermost in the cluster.

## 5. Best Free and Open Source Log Viewers for Linux - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2017/10/log-analyzers.jpg)
**Source:** https://www.linuxlinks.com/logfileviewers/ · **Karakeep:** `pppzvsmszkv2jnh5x7f8ah36`

**In short:** A LinuxLinks category index of free log viewers for Linux, split into terminal, CLI filter, graphical/web and systemd journal groups; no specific tool is named, so it is a map of the landscape rather than something to install.

**Key points:**
- Covers four viewer groups: terminal log viewers, command-line filters/highlighters/watchers, graphical and web-based viewers, and Linux system log and systemd journal viewers
- Related categories listed: console log file analyzers and log analyzers
- Traditional utilities tail, less and grep are noted as still invaluable alongside dedicated viewers
- systemd journal is described as structured records with metadata enabling sophisticated filtering
- Written by Steve Emms, dated December 4, 2026

**Details:** The article is a roundup index rather than a review of one tool. It explains why dedicated log viewers help on busy Linux systems, splits the field into four categories with short descriptions, and points at two related analyser categories. It gives practical guidance on choosing by data type, volume and environment, including SSH-friendly terminal viewers and multi-gigabyte graphical ones. There are no version numbers, prices or named projects in the body itself, so the useful part for me is the category map, which lines up with the monitoring and alerting gap in the homelab.

**For my projects:** Nothing for my projects, log viewing is only described as categories, with no named installable viewer to run or replace host-watch.

**Projects:**
- [tail](https://github.com/tailscale/tailscale): The easiest, most secure way to use WireGuard and 2FA. - tailscale/tailscale.
- [less](https://github.com/less/less.js): Less. The dynamic stylesheet language.
- [systemd](https://github.com/systemd/systemd): The systemd System and Service Manager . Contribute to systemd/systemd development by creating an account on GitHub.

## 6. I tried Amazon’s new open-weight model... can it beat China?, by Fireship
![](https://i.ytimg.com/vi/jB7dhzsucMs/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=jB7dhzsucMs · **Karakeep:** `q8h44rbd0ocjf0fosdzvyxsv`

**In short:** Amazon Ergo is a huge open-weight coding model aimed at enterprises, with fast Bedrock pricing but a weak public benchmark showing and a 626 GB footprint. I would say it is interesting for model hosting, not a clear upgrade for my coding pipeline.

**Key points:**
- Ergo is a 1.1 trillion parameter open-weight mixture-of-experts coding model with a million-token context window.
- It is text only, and Amazon claims it was not built for benchmaxing.
- On Amazon's internal FMR bench, Ergo scored 65 against Kimmy K3.1 Pro's 59, while Kimmy won 8 of 9 public benchmarks.
- On Bedrock it costs $1 per million input tokens and $3 per million output tokens, running at over 400 tokens per second on Amazon's M3 chips.
- The weights are 626 GB, and selling API access to the model itself above $20 million per year needs a written agreement with Amazon.
- On Thorobench, Ergo scored 0.4, behind Gemini Argon and Fable 5.2.

**Details:** Peter DeSantis announced Ergo at AWS re:Invent as Amazon's answer to Chinese open-weight coding models, pitching it as a model from a partner enterprises can trust. The model is 1.1 trillion parameters, text only, and has a million-token context window. Amazon's own FMR bench puts Ergo ahead of Kimmy K3.1 Pro, but that is an internal test, and Kimmy still won 8 of 9 public benchmarks. On Bedrock the pricing is $1 per million input tokens and $3 per million output tokens, with over 400 tokens per second on Amazon's M3 chips. The weights are 626 GB, and the licence lets you fine-tune and ship products, but selling API access to the model itself above $20 million per year needs Amazon's written agreement. The live demo was a 3D horse built with zero bones and a Thorobench score of 0.4, so I would say the benchmark story is not very strong. Even so, the open weights and enterprise framing make it worth watching for model hosting.

**For my projects:**
- homelab-2nd: sit next to llm-hub as an additional coding model backend, reachable through the same gateway. Would fit if the 626 GB weights and Bedrock-only hosting leave no local serving path for the M1 Air or the k3s cluster.

## 7. Expanding AI access for California’s public servants, by OpenAI
![](https://images.ctfassets.net/kftzwdyauwt9/6wcHLEkeEtCghCAbtZsWQS/f4328839de693e50df949dce0aeb57d9/expanding-ai-access-california-public-servants-social.png?w=1600&h=900&fit=fill)
**Source:** https://openai.com/index/expanding-ai-access-california-government/ · **Karakeep:** `r2jpcnp5wy80s15p44lcoej8`

**In short:** OpenAI struck a statewide deal to put ChatGPT Enterprise in front of California's state and local government workers, with no platform fee per user and a 50% usage discount. It is a sales announcement dressed up as public service, and there is nothing here I can run.

**Key points:**
- OpenAI for Government partnership with the State of California
- ChatGPT Enterprise for state and local government workforce
- No monthly platform fee per user and a 50% discount on usage
- No minimum seat count or spending commitment
- Part of the broader OneGov 2.0 initiative
- Informational webinar on December 10; agencies request a quote via sites-contract@openai.com

**Details:** OpenAI's pitch is that California's public servants get the same AI tools transforming industries, so applications get processed faster and budgets get reviewed quicker. The actual terms are ChatGPT Enterprise with no monthly platform fee per user and a 50% discount on usage, no minimum seats, and agencies can start with one local priority. The Minnesota and North Carolina anecdotes are the usual proof by anecdote: linguists drafting translations in under 48 hours, a treasurer's office finding unclaimed money. I would say the interesting part is the pricing structure, not the mission statement. It is a volume play dressed up as civic duty, and the real customer is the government procurement office.

**For my projects:** Nothing for my projects, a chat assistant job, but it is a hosted per-user SaaS with no Kubernetes path, backup story or metrics, and nothing in my projects needs a government chatbot.

**Spark (homelab-2nd):** Build a simple cost model for llm-hub that compares per-user SaaS quotes against the current self-hosted LiteLLM and Ollama spend

## 8. Post-Quantum news break TechCEO., by Kai Lentit
![](https://i.ytimg.com/vi/7g2nBn9aO0o/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/7g2nBn9aO0o · **Karakeep:** `ejmszz7umf3ihr750ro07us1`

**In short:** A comedy short about a clueless CEO demanding post-quantum crypto and model migrations while ignoring the dark mode toggle. Funny, and not a tool I can run.

**Key points:**
- YouTube short by Kai Lentit, transcribed by Parakeet
- Joke about a CEO migrating systems to post-quantum cryptography, then to an open-weight model, then to energy-based models
- Running gag: the dark mode toggle is still broken
- No product, no version, no licence, no download

**Details:** I read the transcript and it is a skit, not a release. A CEO keeps ordering the engineers to migrate everything to whatever buzzword he heard that morning, from post-quantum crypto to a 2.7 trillion parameter open-weight model to energy-based models, while the actual bug, the dark mode toggle, sits there unfixed. The punchline is the engineers quietly going back to migrating a C library to Rust while being told the system is compromised. I would say it is a good two-minute laugh and nothing more. There is no software here to evaluate, no version to pin, and no service it would replace. So yeah, that's that.

**For my projects:** Nothing for my projects, no software to run and no service it would replace, it is a skit.

## 9. What It Actually Costs to Run Qwen 4 Locally?, by Kai
![](https://i.ytimg.com/vi/3P1VIw47tgQ/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=3P1VIw47tgQ · **Karakeep:** `vd62ano1iqcd3t3gtgo2adna`

**In short:** Qwen 4 35B is a MoE model where only about 3 billion parameters work per token, and the real cost question is read speed, not whether it fits. I would say it is worth a look for local agent work if you already have a 24GB card.

**Key points:**
- Mixture of experts with 256 experts, 8 plus one shared active per token, so about 3 billion of 35 billion parameters do the work.
- Artificial Analysis intelligence index 25, top open model under 150 billion parameters.
- Unsloth 4-bit IQ4 is 24.7GB model plus 11.5GB n-gram; a 3-bit build fits in 18GB.
- Hosted price is 6 cents per million tokens read, 36 cents written, 0.3 cents cached; one benchmark task is about 55 cents.
- A 24GB card reads about 27 times faster than it writes; a 12GB card reads a little under 4 times faster.
- Apache 2.0 licence; no public API yet, Alibaba says it is coming soon.

**Details:** The video argues that fitting the model is the easy part and the bill comes from reading. Qwen 4 35B reads 16.4 billion tokens and writes 175 million in the benchmark suite, which is 94 read tokens for every written token, and the hosted task works out to about 55 cents. The n-gram table is a 20 billion parameter lookup that can live in system RAM or on an SSD, with only about a 1.5% speed loss, so it does not need to eat VRAM. For chat on hardware that already fits the 3-bit or 4-bit file, the write speed is fast enough, but agent work is where prefill dominates. If I were buying for agents, I would buy one 24GB card that holds the whole model rather than offloading across RAM.

**For my projects:**
- homelab-2nd: Run Qwen 4 35B behind llm-hub for prefill-heavy agent workloads instead of hosted tokens. Would fit if a 24GB card that holds the whole model without RAM offload.

## 10. A Tampermonkey script that downloads IKEA 3D models as GLB files, by Open-source Projects
![](https://opengraph.githubassets.com/1/apinanaivot/ikea-3d-model-download-button)
**Project:** [ikea-3d-model-download-button](https://github.com/apinanaivot/ikea-3d-model-download-button)
**Source:** https://www.opensourceprojects.dev/post/ikea-3d-model-download-button · **Karakeep:** `f7c6gyikxgkaxa7gtnqb2w9d`

**In short:** A Tampermonkey userscript that adds a Download 3D button to IKEA product pages and saves the model as a GLB file. It is a focused, single-purpose tool for personal home planning, and there is nothing in my projects that would use it.

**Key points:**
- Browser userscript installed via Tampermonkey, hooks into IKEA product pages that have a View in 3D button
- Downloads the model as a .glb file with automatic naming in the format [Product Name] - [Color].glb
- Works across IKEA's different language versions and regional sites
- Optional GLB conversion (updated 3.11.2026) decompresses Draco geometry and converts WebP textures to PNG or JPG
- Personal-use disclaimer included, respects IKEA's terms of service
- Source: github.com/apinanaivot/ikea-3d-model-download-button

**Details:** So this is a small Tampermonkey script that puts a Download 3D button next to IKEA's own View in 3D button, and clicking it hands you the actual .glb file of the furniture. It works across the regional IKEA sites, names the file after the product and colour so you do not end up with model_01.glb through model_12.glb, and the optional conversion unpacks Draco geometry and swaps WebP textures for PNG or JPG so Blender and friends do not choke on it. The README's update from 3.11.2026 says it still works on the latest IKEA site. Setup is a few minutes: install Tampermonkey, paste the script, and on Chrome turn on Allow User Scripts. If the button does not show, refresh or try Ctrl + Alt + D.

I would say it is a genuinely useful little tool for someone who plans rooms in Blender and shops at IKEA, and it is honest about being personal-use only. For me it does not land anywhere, since none of my projects download or render IKEA furniture models.

**For my projects:** Nothing for my projects, It downloads IKEA furniture models as GLB, and none of my projects have a job for that.

## 11. NVIDIA Killed FP64, So Researchers Faked It #programming #nvidia #computerscience, by Better Stack
![](https://i.ytimg.com/vi/XR4Z2im4-2g/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/XR4Z2im4-2g · **Karakeep:** `iwks7ye3pm9mcbiki41e9gpb`

**In short:** A Zurich team found a way to fake FP64 double precision on NVIDIA's AI chips using the Ozaki scheme, running up to 83 times faster than the B300's own FP64 hardware. I would say it is interesting research but nothing I can run.

**Key points:**
- NVIDIA's B200 does around 40 teraflops of FP64, while the B300 drops to roughly 1.2 teraflops.
- The B300 cuts FP64 and INT8 to make room for low precision formats like FP4.
- The trick is the Ozaki scheme: scale FP64 matrices into integers, split into remainders, multiply in INT8 or FP8, and stitch back together with the Chinese remainder theorem.
- The new FP8 scheme needs 30 matrix multiplications instead of 42, and there is a first version that works in FP6.
- The FP4 version needs 59 GMMs and runs up to 83 times faster than the B300's built-in FP64.
- Researchers from Zurich; published under the title playing on FP64, INT8 and FP4.

**Details:** FP64 or double precision is what scientific computing runs on, since tiny rounding errors pile up over billions of operations. AI workloads do not need that precision, so NVIDIA has been cutting FP64 performance on newer chips to make room for low precision math. The B200 still does around 40 teraflops of FP64 while the B300 drops to roughly 1.2 teraflops. The Ozaki scheme fakes FP64 using the low precision tensor cores instead: scale the matrices into integers, divide by a few small numbers and keep the remainders, multiply those remainders exactly in INT8 or FP8, then stitch the result back together with the Chinese remainder theorem. The only errors come from rounding to integers at the start and back to FP64 at the end. Each extra number means more matrix multiplications, so the researchers searched for the cheapest combination. The FP8 version needs 30 instead of 42, there is a first FP6 version, and the FP4 version needs 59 GMMs, which they showed is close to optimal. On the B300 that FP4 version runs up to 83 times faster than the chip's own FP64. So yeah, double precision could end up living in software instead of dedicated hardware.

**For my projects:** Nothing for my projects, FP64 emulation on NVIDIA hardware is a research result, not software I can run, and none of my projects need double precision math.

**Spark (homelab-2nd):** Benchmark local models on the M1 Max against FP4/FP8 tensor-core emulation to see whether cheaper precision changes image or agent inference costs

## 12. Portal 2’s Source Code Leaked (and it’s hilarious), by Better Stack
![](https://i.ytimg.com/vi/akZinGn4vgI/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=akZinGn4vgI · **Karakeep:** `eoz6a8silrc4uxgv9jv5x5go`

**In short:** A YouTube video walking through the funniest comments in Valve's leaked Portal 2 (and wider Source engine) codebase, from GLaDOS taunts to a 30-second timeout with 'It's too scary to figure out why'. Good fun, nothing to run.

**Key points:**
- The leak is almost 17,000 files and covers Team Fortress 2, Dota, Left 4 Dead and a Half-Life 2 Episode 3 folder, not just Portal 2
- The repo contained roughly 2,600 TODOs, 2,700 FIXMEs and over 800 instances of the word hack
- The ant lion guard 30-second timeout comment was already public in Valve's own SDK on GitHub since June 2013
- The Episode 3 folder holds unshipped weapons (ice gun, flamethrower, teleport gun, weaponizer) and a blob enemy whose tech became Portal 2's paint gels
- The video's conclusion: even great games are held together by apologies and developer suranger bugs

**Details:** The video is a tour of developer comments found in the leaked code, starting gentle and working up to the unhinged. Highlights include a Shrdinger's Cube with a variable called Shroudinger Dangling, a combine soldier printing 'O crap' when hit by a physics object, and a Team Fortress 2 crate series number stored as a float 'because we hate ourselves'. The funniest tier has a door code described as the most hacked, evil, bastardized thing the author had ever seen, and a developer who drew an angle-cut diagram for an item icon with the hope that the code is so awful they are never allowed to write UI again.

The most viral comment, the ant lion guard's 30-second timeout, turns out to predate this leak and already lived in Valve's public SDK. The video closes on the Episode 3 folder and a single-frame multiplayer pop with fifteen k's on the end of a what-the-fuck. Nothing here is actionable, just a reminder that shipping code is messy.

**For my projects:** Nothing for my projects, not software to run; it is a video tour of leaked game code comments, nothing to install or replace.

## 13. Custom PS2 Motherboard, NO EMULATION | PS2 Portable Pro, by Macho Nacho Productions
![](https://i.ytimg.com/vi/jVVO2HKoL2g/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=jVVO2HKoL2g · **Karakeep:** `qep1pfs2ogivjmnlnm7hwvux`

**In short:** A one-man reverse-engineered custom PS2 motherboard built into a handheld that runs real PS2 hardware with no emulation, open source but closer to manufacturing your own console than following a mod tutorial. Impressive, but not something I could ever build.

**Key points:**
- Built by Patrick from Austria, online name Cheeky, started in 2022, roughly three years of work
- Reuses only six original Sony chips: Emotion Engine, Graphic Synthesizer, MechaCon, DSP, Ethernet PHY, System Clock PLL
- 5-inch 480x800 IPS display, 600g weight, around 4.5 hours of battery life
- PS1 games run via DKW driver or Ember; games stored on micro SD cards acting as PS2 memory cards
- Open source, but requires advanced BGA rework, PCB assembly, FPGA tools and custom reflow equipment

**Details:** Patrick reverse engineered the PS2 Slim (SCPH-79000/90000) and designed a new motherboard around only the essential proprietary chips, integrating power management, controls, boot ROM, UI and an FPGA digital video processor on one board. The result is a 600g handheld with a 5-inch IPS display, Hall effect sticks, Vita face buttons, Switch OLED speakers and a 3.5mm jack, plus two SD-card-sized slots that double as PS2 memory cards and can move saves to a real PS2. Battery life is around 4.5 hours, comparable to a Switch 2, and he estimates 50 to 60 games played for 1000 hours across 40,000 kilometres of commuting. The cons are difficulty and cost: nobody else has completed a build yet, and sourcing parts plus equipment is expensive. Future plans include a removable Wi-Fi adapter, a 4x3 display and possibly replacing the DSP and MechaCon with an FPGA, leaving just two original chips.

**For my projects:** Nothing for my projects, it is a custom PS2 motherboard build, not software I could run, and no project has a hardware console line.

## 14. Wasabi Wallet - privacy-focused Bitcoin wallet - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/12/bitcoin-cryptocurrency-investing-concept-3d-rendering.jpg)
**Project:** [WalletWasabi](https://github.com/WalletWasabi/WalletWasabi)
**Source:** https://www.linuxlinks.com/wasabi-wallet-privacy-focused-bitcoin-wallet/ · **Karakeep:** `b76429hs3r66rwcerhi2dpfw`

**In short:** Wasabi Wallet is a non-custodial, privacy-focused Bitcoin wallet with Tor, CoinJoin and hardware wallet support, but the original zkSNACKs coordinator is gone. I would say it is a solid open source option if you want CoinJoin privacy, provided you are willing to find a new coordinator.

**Key points:**
- Non-custodial Bitcoin wallet with locally controlled private keys, MIT licence
- Integrated Tor networking and compact block filters to limit address leakage
- CoinJoin via the WabiSabi protocol with automatic rounds and user-defined privacy targets
- Original zkSNACKs coordinator closed, so an alternative coordinator must be configured
- Hardware wallet support through HWI, PSBT workflows, and local Bitcoin Core node connection
- Cross-platform on Linux, macOS and Windows, written in C#, with an RPC interface

**Details:** Wasabi Wallet is a graphical, non-custodial Bitcoin wallet built around financial privacy. It routes traffic over Tor, uses compact block filters to spot relevant transactions without handing addresses to external servers, and offers CoinJoin through the WabiSabi protocol so multiple users can blend their transactions. It also does the ordinary things: conventional payments, hardware wallet support, manual coin control, fee estimation, and connecting to your own Bitcoin Core node.

The catch is operational. The original zkSNACKs CoinJoin coordination service has shut down, so anyone wanting CoinJoin rounds now has to configure an alternative coordinator. That is a real dependency to weigh before relying on it. It is free and open source under the MIT licence, and it runs on Linux, macOS and Windows.

**For my projects:** Nothing for my projects, a Bitcoin wallet with CoinJoin privacy; nothing in my projects handles cryptocurrency or payments.

## 15. 🚨🚨 THE JENSEN TRIALS -- Geohots predicted RSA? 🚨🚨, by The PrimeTime
![](https://i.ytimg.com/vi/zUsmoJNBpws/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=zUsmoJNBpws · **Karakeep:** `uuh0x060zcjh6lczf78serlp`

**In short:** A PrimeTime video about the Jensen trials and a Geohot RSA prediction; no body was available, so I can only judge the title.

**Key points:**
- Source: The PrimeTime YouTube channel
- Title references the Jensen trials and Geohot
- No transcript or article text was available
- Video format, no runnable software
- Candidate links: none

**Details:** This is a video from The PrimeTime with a title that points at the Jensen trials and a claim that Geohot predicted RSA. I could not fetch the body, so I have no transcript, no timestamps, and no way to check what was actually said. The title alone suggests a finance or legal drama angle around Jensen, with a side note about Geohot and RSA, which is not something I can verify or use. It is a watch item, not a tool, so there is no service it would replace or extend in my homelab. I would treat it as background noise until a transcript shows up.

**For my projects:** Nothing for my projects, it is a video, not software I could run, and no project has a video-watching job.

**Spark (morning-brew):** a transcript fetcher for PrimeTime videos could feed the same writer pipeline as the Karakeep bookmarks

## 16. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/tuxedo-launches-infinitybook-pro-14-gen11-amd-only-linux-laptop-with-3k-display · **Karakeep:** `ovh0znb5isa3szn1d0xy4fg9`

**In short:** TUXEDO put a 14 inch AMD Linux laptop with a 3K screen on preorder for 1,335 EUR. Good specs on paper, but it is hardware I am not buying this month.

**Key points:**
- AMD Ryzen AI 9 HX 470 with 12 cores, 24 threads, 5.2 GHz clock speed, 24 MB L3 cache and Radeon 890M graphics
- 3K 2880x1800 display at 243 ppi, 16:10, 100% sRGB, 120 Hz and 500 nits
- Up to 128 GB DDR5 5600 MHz RAM and up to 16 TB PCIe 4.0 NVMe storage
- Base config is 1,335 EUR with 16 GB RAM and 500 GB SSD, shipping starts end of December 2026
- Ships with TUXEDO OS, Ubuntu 26.04 LTS or Ubuntu 24.04 LTS

**Details:** So this is the InfinityBook Pro 14 Gen11, an AMD-only 14 inch laptop with an all-aluminum chassis and a 3K panel. It has the usual port mix, including USB4, HDMI 2.0b, Gigabit LAN and a full-size card reader, plus Wi-Fi 6E and Bluetooth 5.2. The comments were not gentle about only one USB-C port.

I read about it, I did not run it. It looks like a capable travel machine, and the 120 Hz screen at 500 nits is the part I would notice first. Still, it is a laptop purchase, not a service for my cluster, so there is no real fit here.

**For my projects:** Nothing for my projects, it is a laptop I would buy, not a service I could run, so nothing in my projects has a job for it.

## 17. Sam Altman doesn’t like my new server, by Jeff Geerling
![](https://i.ytimg.com/vi/d2FmeQkUqtc/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=d2FmeQkUqtc · **Karakeep:** `zsy0qu6uikp0aaa7p6m9l8g2`

**In short:** Jeff Geerling builds a sub-$6,000 local AI server on two AMD R9700 GPUs and finds it handles bug fixes and infra testing but not one-shot app builds.

**Key points:**
- Two AMD R9700 GPUs, 64 GB total VRAM, AMD Ryzen 9950X, 64 GB DDR5, 2 TB NVMe, ~$6,000 all in
- Idle draw ~56 W, up to ~700 W under load; 200-500 tokens/sec with pre-fill at 200-3,000 tokens/sec
- Runs Qwen 3.8 for code tasks; Turnstone agent does PR review, bug fixes and research
- Second PCIe slot sometimes downgrades from Gen 5 to Gen 4
- Patrick from Serve the Home built a twin with two Intel B70s
- Geerling keeps a separate GearlingBot GitHub account and a sandboxed container environment for agents

**Details:** Jeff Geerling took Sam Altman's comment about local AI personally and built a server for under $6,000 to see whether a small, tuned model on two GPUs could do real coding work without sending data to OpenAI or Anthropic. The build uses two AMD R9700 cards at $1,900 each, which he calls the best VRAM-to-price option right now, plus an AMD Ryzen 9950X, 64 GB of DDR5 and a 2 TB NVMe, all in a 4U rack-mount case. He admits local AI servers are not for everyone, and the hardware is only half the battle. On the software side he runs Qwen 3.8 through a Turnstone agent, pointing it at his 350 GitHub repos for PR review, bug-fix reproducers and infra testing, inside a sandboxed container environment under a separate GearlingBot account. The server draws 56 W at idle and 600-700 W under load, and he puts the electricity cost at a few pennies for a 20-minute research task. His verdict is plain: for bug fixes and infrastructure testing, yes; for one-shot app builds or huge refactors, not yet. He also warns against trusting the model too far, since even frontier models are overconfident and flattering.

**For my projects:**
- homelab-2nd: add a self-hosted Qwen box next to llm-hub to close the cheaper-local-models gap. Would fit if needs the two AMD R9700 GPUs (or equivalent) to run it; nothing in the cluster today has that hardware.

## 18. SambaNova - Optimizing Your Latency Budget, by Sam Witteveen
![](https://i.ytimg.com/vi/ggIiousIwMo/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=ggIiousIwMo · **Karakeep:** `k4j2zqbfd1vfttgd1ettbkvd`

**In short:** SambaNova's SambaCloud is a hosted inference API for big open-weight models on their own RDU chips, pitched as fast enough to change what agent harnesses you can build. I would say it is a cloud provider pitch with some useful latency-budget framing, not something I can run.

**Key points:**
- SambaNova founded 2017, focused on inference rather than training
- SambaCloud serves large open-weight models such as GLM 5.3 and Minimax M3.1 flash
- OpenAI chat completions and Anthropic messages formats both supported
- Custom RDU chips (SN40 shipping, SN50 rolling out), data-flow architecture
- States it never sees or collects prompts or data
- Hands-on workshop in Sydney on 9 December 2026

**Details:** The video is built around one idea: every agent has a latency budget, and fast inference decides how much of it you can spend on reasoning, extra tool steps or best-of-N sampling. Three patterns are shown on SambaCloud: single call versus eight parallel samples with a judge model, a sequential agent loop with four tools, and a fan-out of five agents merged and retested. The pitch is that parallel calls on fast inference buy more reliability than one slow chain. SambaNova builds its own RDU chips instead of using GPUs, and the workshop side covers disaggregated inference. Fine as a concept, but it is a sponsored cloud-provider demo, so take the speed claims as marketing until independently checked.

**For my projects:** Nothing for my projects, it is a hosted cloud inference API with no self-hosted path, so nothing in my projects runs it.

## 19. Google stop banning People, by The PrimeTime
![](https://i.ytimg.com/vi/LB9xMieVSkQ/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=LB9xMieVSkQ · **Karakeep:** `ndjk4hfky24yuvqmvean7ao5`

**In short:** A PrimeTime video about Google's account bans and the confusing Anti-Gravity terms of service, set against Google overtaking Anthropic on OpenRouter token usage. It is commentary, not software, so there is nothing to run.

**Key points:**
- Google passed Anthropic on OpenRouter token usage for the first time on November 29th
- A user called Noah had his Google account banned after using Anti-Gravity, and CEO Sundar Pichai replied on X
- The ban was described as an automated account security signal triggered by using Anti-Gravity on a dormant account
- Updated terms now permit calling Anti-Gravity via its CLI, including headless mode and wrapping with a third-party UI via agent client protocol
- Internal APIs, such as usage endpoints, remain unsupported when called directly by third-party tools
- Sharing, pooling or reselling individual entitlements across multiple users is prohibited

**Details:** So Google finally beat Anthropic on OpenRouter token usage, and the celebration came with a banned account, which is very on brand. The video walks through the Noah case, Sundar Pichai's reply on X, and the updated Anti-Gravity terms of service. The new terms allow running the unmodified Anti-Gravity client through supported interfaces, including headless CLI use and wrapping with a third-party UI. Direct calls to internal APIs are still not supported. The speaker's main complaint is that the rules are tangled: the endpoints exist and work with the OAuth token, yet using them outside the official client can get you banned. He also mocks the data deletion process, which requires emailing support. The model itself, Neon, gets praise, and the whole thing is framed as Google winning the race while making the rules up as it goes. I would say it is an entertaining rant about corporate speak rather than anything actionable.

**For my projects:** Nothing for my projects, it is commentary about Google account bans and TOS, not software I could run, so there is no job in my projects for it.

## 20. One Image Can Hijack a Backdoored AI Model (TrojanMaxxing) #ai #security #huggingface, by Better Stack
![](https://i.ytimg.com/vi/I2ams28_rdo/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/I2ams28_rdo · **Karakeep:** `g5ynuhlvw3usj0buhnno5991`

**In short:** Researchers showed an AI agent can backdoor small open-weight vision models for $9 to $30 without training, and their auditor caught every case in the tests, but this is a warning rather than something I can run.

**Key points:**
- Purdue University paper titled Trojan Maxing.
- The agent was banned from training and edited weights by hand in a sandbox with no internet.
- Attack success was 93 to 100 percent on moderation models and 100 percent on PolyGemma OCR benchmarks.
- The read-only LLM auditor flagged every backdoored model and no clean one.
- Tests covered models from 0.5 billion to 4 billion parameters.

**Details:** The idea is simple: many people pull models from Hugging Face and ship them straight into production without retraining, so a tampered weight file might not be noticed. The researchers gave Claude Opus 5.5 and Mythos 5.2 in Claude Code two jobs: design a near-invisible visual trigger, then edit the model weights so the trigger causes misbehaviour. It worked on moderation models like Shield Gemma and QwenGuard, and on OCR models like PolyGemma and Qwen2-VL, while normal accuracy barely moved. They also found that quantising did not scrub the backdoor in at least one Shield Gemma case. The useful part is the auditor that inspects weights without running the model, but it only covered fairly small models. I would say it is worth treating open-weight models like any other third-party dependency.

**For my projects:** Nothing for my projects, It is a research paper on backdooring open-weight models, not a tool I can run, and nothing in my projects has a model-weight auditing job.

## 21. 25 Best Free and Open Source Linux Relational Databases - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2022/05/sql-letters-wooden-cubes-concept-white-gift-box-background.jpg)
**Source:** https://www.linuxlinks.com/excellent-free-linux-relational-databases/ · **Karakeep:** `x5mmxsxmmt92gc7i5e6hale0`

**In short:** A LinuxLinks roundup of 25 open source relational databases. Handy as a list, but nothing here replaces the Postgres I already run.

**Key points:**
- 25 open source RDBMS are listed, including PostgreSQL, MariaDB, MySQL, SQLite, TiDB, DuckDB, Turso, YugabyteDB, rqlite, MonetDB, Dolt, PGlite, OceanBase, libSQL, Firebird, H2, HSQLDB, CrateDB, CUBRID, IvorySQL, Apache Cloudberry, Virtuoso, RisingWave, PolarDB-X and openGauss
- The piece is a directory-style roundup with one-line descriptions, not a benchmark or review
- No versions, prices, licences or performance numbers are given beyond the short blurbs
- My homelab already runs Postgres on CloudNativePG with backups and WAL to MinIO

**Details:** This is a broad catalogue of free relational databases for Linux, from embeddable engines like SQLite and PGlite to distributed systems like TiDB and YugabyteDB. It is useful for spotting names I had forgotten, but it does not test anything or say which one is worth running. For my setup, the honest answer is that Postgres is already the database, so a list of 25 more does not move anything. If I ever wanted a second engine, it would still have to bring a real Kubernetes path, backups and metrics. So yeah, that's that.

**For my projects:**
- homelab-2nd: would sit next to CloudNativePG Postgres as a second engine, but only if it brings a Kubernetes path, backups and metrics. Would fit if no Kubernetes path, backup story or metrics are named for any of the 25 databases.

**Projects:**
- [PostgreSQL](https://www.postgresql.org/): The world&#x27;s most advanced open source database.
- [MariaDB](https://mariadb.org/): MariaDB Foundation - MariaDB.org.
- [MySQL](https://www.mysql.com/): MySQL.
- [SQLite](https://www.sqlite.org/): SQLite Home Page.
- [TiDB](https://github.com/pingcap/tidb): TiDB is built for agentic workloads that grow unpredictably, with ACID guarantees and native support for transactions, analytics, and vector search. No data silos. No noisy neighbors. No infrastruc...
- [DuckDB](https://github.com/duckdb/duckdb): DuckDB is a high-performance analytical database system - duckdb/duckdb.
- [Turso](https://github.com/tursodatabase/turso): A SQL database in Rust: SQLite-compatible, now also speaking Postgres (experimental). The LLVM of databases. - tursodatabase/turso.
- [YugabyteDB](https://github.com/yugabyte/yugabyte-db): YugabyteDB - the cloud native distributed SQL database for mission-critical applications. - yugabyte/yugabyte-db.
- [rqlite](https://github.com/rqlite/rqlite): The lightweight, fault-tolerant database built on SQLite. Designed to keep your data highly available with minimal effort. - rqlite/rqlite.
- [MonetDB](https://www.monetdb.org/): [BOT-WALL].
- [Dolt](https://github.com/dolthub/dolt): Dolt – Git for Data. Contribute to dolthub/dolt development by creating an account on GitHub.
- [PGlite](https://github.com/electric-sql/pglite): Embeddable Postgres with real-time, reactive bindings. - electric-sql/pglite.
- [OceanBase](https://github.com/oceanbase/oceanbase): OceanBase is the unified distributed database for the AI era — open-source, multi-model, one engine for your most demanding workloads. - oceanbase/oceanbase.
- [libSQL](https://github.com/tursodatabase/libsql): LibSQL is a fork of SQLite that is both Open Source, and Open Contributions. - tursodatabase/libsql.

## 22. Wellbeing and AI use: a study of 2,000 Claude users, by Anthropic
![](https://assets.claude.com/88a06e9ee9e95995aae05ded4557170f752e69de.jpg)
**Project:** [anthropic.com](https://www.anthropic.com/research/wellbeing-ai-use)
**Source:** https://www.anthropic.com/research/wellbeing-ai-use · **Karakeep:** `tqkqngx4pu6d1g6a2cbb75bv`

**In short:** Anthropic surveyed about 2,000 Claude users on wellbeing and followed up with 624 of them six months later. The headline is that how people use AI matters more than how much they use it, and the enterprise framing is about selling concern.

**Key points:**
- About 2,000 Claude users surveyed in March 2026, 624 followed up in September 2026
- Four wellbeing measures: life satisfaction, capabilities, self-knowledge, relationships
- Capabilities score fell from 4.21 to 4.12 over six months, down 0.27 for 18-24 year olds
- Amount of Claude use showed almost no link to wellbeing; intentionality and augmentation views did
- Observational study, so no causal claims
- Published Dec 2, 2026 by the Societal Impacts team

**Details:** So this is Anthropic's wellbeing study, and it reads like a research paper that wants to be a product announcement. The numbers are modest: a 0.09 point drop on a five-point scale, no causal link to Claude use. The interesting bit is the split between how and how much people use it. Intentional users scored higher, resigned users lower, and young adults scored lower across the board. That is worth knowing if you are building agents for people, but it is not a tool. It is a survey. I read about it, I did not run it. For my own projects the value is thin. The agent fleet could take the intentionality framing seriously, meaning approval gates and deliberate use over habit, but that is a policy question, not software. The code factory already has review gates, so nothing changes there. It is a bummer there is no actionable hook, but that is the honest read.

**For my projects:** Nothing for my projects, It is a wellbeing survey, not runnable software, and none of my projects has a job for wellbeing measurement or survey tooling.

## 23. mpcube - album-centric terminal MPD client - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2022/02/hifi-speakers-system-closeup.jpg)
**Project:** [mpcube](https://github.com/paulchambaz/mpcube)
**Source:** https://www.linuxlinks.com/mpcube-album-centric-terminal-mpd-client/ · **Karakeep:** `odu117g98lffndqype8oabts`

**In short:** mpcube is a Go terminal client for MPD built around album listening, with fuzzy search and vim-style keys. I would say it is nice for MPD users, but it has no home in my setup.

**Key points:**
- Album-centric terminal client for the Music Player Daemon
- Written in Go by Paul Chambaz
- Licensed under GNU GPL v3.0
- Fuzzy search by artist and album, ranked by match quality
- Vim-inspired shortcuts, random selection, TOML config
- Automatic reconnection with exponential backoff

**Details:** mpcube puts album listening first: selecting an album replaces the MPD queue with that album's tracks, and selecting a track starts from that recording. The interface splits album and track panels, with smaller areas for playback, volume and progress. It supports fuzzy search, cycling through matches, random album or track selection, shuffle and repeat, configurable volume and seek steps, and a TOML file plus environment variables and command-line arguments for configuration. The downside is plain: it is only useful where MPD already runs, and I do not have an MPD service in the homelab. So yeah, that's that.

**For my projects:** Nothing for my projects, MPD playback, and I have no MPD service in the homelab.

## 24. Messaging Interoperability: WhatsApp brings group messaging to third-party chats in Europe, by Meta Newsroom
![](https://about.fb.com/wp-content/uploads/2022/02/Phone-user.jpg?w=1200)
**Source:** https://about.fb.com/news/2026/12/messaging-interoperability-whatsapp-brings-group-messaging-to-third-party-chats-in-europe/ · **Karakeep:** `cvlazgua5cdjf9qc6tqrryon`

**In short:** WhatsApp is rolling out third-party group chats in Europe under the DMA, with Balsio first live. It's a platform move by Meta, not something I could run.

**Key points:**
- WhatsApp users in Europe with third-party chats turned on can now start or join groups with people on supported third-party apps
- Group chats support text, photos, videos, files and voice messages, same as one-to-one third-party chats
- Balsio (formerly BirdyChat) is the first partner live; other existing partners expected to follow
- Third-party apps must use the same level of end-to-end encryption as WhatsApp under DMA requirements
- Feature is optional and can be toggled on or off at any time; available only in the European Region

**Details:** Meta's Newsroom post announces that WhatsApp is starting to roll out third-party group chats in Europe, building on one-to-one interoperability from last year under the Digital Markets Act. Users who have third-party chats enabled will see a notice over the coming weeks explaining how group chats work and how to choose who can add them to a third-party group. People can block and report third-party users like any other WhatsApp contact. Nothing here is software I could run or extend; it is a compliance feature on Meta's side that my Mattermost setup has no reason to touch.

**For my projects:** Nothing for my projects, Chat interoperability is not a service I run; my chat is Mattermost, and this is a compliance feature on Meta's side.

## 25. Linux Candy: WallCycle brings animated transitions to your desktop wallpaper - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/03/029-candy.png)
**Project:** [WallCycle](https://github.com/nightranger73/WallCycle)
**Source:** https://www.linuxlinks.com/linux-candy-wallcycle-animated-wallpaper-transitions/ · **Karakeep:** `drein6e5wza73wpq6od4rfeq`

**In short:** WallCycle 0.4.2.1 is a Linux desktop wallpaper app with animated transitions like Ink Dissolve and Shattered Glass, written in Object Pascal under a CC0 licence. The ideas are cute, but the bugs with screen sizing and a second monitor that never changed wallpaper put me off, so I would say it is not worth it for now.

**Key points:**
- WallCycle 0.4.2.1, developer Federico Paolini, licence CC0 1.0 Universal, written in Object Pascal
- Animated transitions (Ink Dissolve, Film Burn, Shattered Glass) need OpenGL 3.3 and a Wayland compositor with layer-shell; otherwise it falls back to a desktop-specific wallpaper tool with no shader effects
- Image sources from a local folder (with subfolders) or from Wallhaven by search term, resolution and aspect ratio
- Brightness filter can set a stricter limit for the leftmost 24% of the screen, behind desktop icons
- Three multi-monitor modes, previous-wallpaper step back, Smart Pause for fullscreen games or unplugged laptops, optional clock overlay
- Gemini reportedly helped write the shaders and OpenGL code; DEB, RPM and AppImage builds, plus an AUR package

**Details:** The LinuxLinks piece is part of their Linux Candy series, so this is eye candy rather than a tool I would build on. WallCycle lets one photograph dissolve into ink or shatter like glass as the next takes its place, and the transitions are chosen individually rather than through a single random button. There is a brightness filter that can check the leftmost 24% of a picture separately, which is the feature I would keep switched on, since icon labels sitting over a dark hillside are the usual reason an otherwise good wallpaper gets rejected. The catch is that on Linux the animated transitions need OpenGL 3.3 and a Wayland compositor supporting layer-shell, so under GNOME on Wayland or in an X11 session the slideshow still works but the shader effects are gone. Testing turned up quite a few bugs too: poor sizing of pictures to fit the screen and, on the second monitor, the wallpaper never changed at all. The reviewer concludes that getting a photograph to fit the screen matters more than how it fades, and sticks with Plasma's own slideshow. So yeah, that's that.

**For my projects:** Nothing for my projects, desktop wallpaper transitions have no matching job in any of my projects, and the thing is a desktop app rather than anything I run in the cluster.

## 26. The second plugin competition winners - Omarchy News, by Omarchy
![](https://omarchy.org/brand/social/nord.png)
**Source:** https://omarchy.org/news/2026/12/the-second-plugin-competition-winners · **Karakeep:** `pkkbd9lhl8wbcylrjeaumv3u`

**In short:** Omarchy's second plugin competition drew 575 votes across 100 entries, and ten plugins split $10,000, led by Station for workspace and display sync at $3,000. It's a desktop plugin scene, so nothing here touches my projects.

**Key points:**
- 575 community voters, 100 plugins entered, top ten share $10,000
- 1st: Station by Yakumy, workspaces/displays/wallpapers in sync, $3,000
- 2nd: Glance Face Unlock by Ayan De, face unlock with liveness detection, $1,500
- 3rd: Omalauncher by Simon Schubert, widget board plus store plus agent, $1,000
- 4th-10th: omacast $750, Omastorm $700, Plume $650, Infomarchy $650, Local AI $600, omalt-tab $600, Lock Screen Explorer $555
- Article dated December 4, 2026, published on omarchy.org

**Details:** The vote was community-run this time rather than judged by a panel, and the money reaches all the way down to tenth place. The winners lean into desktop polish: workspaces, face unlock, launchers, radar, cursors, wallpapers, alt-tab. The one that stands out is Local AI by 0xSero, which picks a model tested on your GPU or CPU, starts it with one click and opens your coding agent on it. That is the closest thing to a real tool in the list, and even that is a desktop front-end for local models rather than something I would run on the cluster or the M1 Air.

Omarchy is DHH's Linux desktop and I don't run it anywhere, so these plugins are not software I can drop into my setup. I read it as a state of the ecosystem note more than anything actionable.

**For my projects:** Nothing for my projects, desktop plugins for Omarchy, and I do not run Omarchy anywhere, so they do not land in any project.

## 27. What the Hell Is Going On With Tech?, by Better Stack
![](https://i.ytimg.com/vi/bgwAISfvg4Q/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=bgwAISfvg4Q · **Karakeep:** `t9956ljh78o8su0h503hm8i4`

**In short:** A Better Stack video on the recent wave of pre-AI-era remote code execution bugs in Java, Nginx, Ruby and PHP, and how AI now turns patches into exploits in hours. I would say it is a sobering reminder that my k3s cluster's update window is the real attack surface, not the bugs themselves.

**Key points:**
- Java, Nginx, Ruby and PHP shipped RCE fixes within three days in November; Nginx runs about 30% of websites
- More vulnerabilities published this year than the previous two years combined
- Java's bug was turned into a working attack by AI in about three hours for under 200
- PHP's bug dates back to 2001, Nginx's HTTP2 counter to 2015, Ruby's to 2016, Java's to 2021
- Anthropic's model produced a working Firefox exploit within an hour of Mozilla's patch, 18 days before the fixed release shipped
- About 70% of serious security bugs in Chrome are memory mistakes in C or handwritten assembly

**Details:** The video is a technical deep dive into four unrelated remote code execution bugs that landed almost together. None of them was written by AI: PHP's has sat in session file handling since 2001, Nginx's in HTTP2 code since 2015, Ruby's in text uppercasing since 2016, Java's in Base64 assembly since 2021. What changed is the tooling on both sides. Fuzzing threw random input at programs and waited for crashes; an AI model reads the code like a reviewer and finds the assumption that breaks. Java's bug is a buffer overflow in handwritten assembly where a minus one becomes a huge copy count, and the extra bytes overwrite a neighbouring array's length. Ruby's is one German letter expanding to two on uppercase, writing one byte past a 20-byte spare buffer. The scarier half is the patch window: once a fix ships, the fix itself shows which lines were wrong, and AI can build an exploit from it. Anthropic did it on Firefox in an hour, 18 days before the patched release. GitLab shipped a release a day after the Ruby and Nginx fixes with both still vulnerable, and took about a week to pick up Nginx's fix. So the danger is not the bugs, it is the time between the fix and my server actually running it.

**For my projects:** Nothing for my projects, patch management and vulnerability scanning is not a job any service in my projects does, and this is a video discussion, not a runnable tool.

## 28. Moka - concurrent in-memory caching library - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/10/Wavy_Tech-01_Single-10.jpg)
**Project:** [moka](https://github.com/moka-rs/moka)
**Source:** https://www.linuxlinks.com/moka-concurrent-in-memory-caching-library/ · **Karakeep:** `c0dpyd7gt1hl6oduadevv0y9`

**In short:** Moka is a Rust in-memory caching library with sync and async interfaces, TinyLFU eviction and atomic population. I would say it is a solid library, but nothing in my stack is Rust, so it has nowhere to land.

**Key points:**
- Written in Rust, Apache 2.0, by Tatsuya Sato and contributors
- Concurrent in-memory cache inspired by Caffeine
- Separate synchronous and asynchronous cache interfaces
- Capacity limits by entry count or total weighted size
- TinyLFU-inspired admission and eviction policies
- TTL, time-to-idle and custom per-entry expiration, plus atomic population to avoid duplicate computation

**Details:** Moka is a concurrent in-memory caching library written in Rust by Tatsuya Sato and contributors, licensed Apache 2.0 and inspired by Caffeine. It ships separate synchronous and asynchronous interfaces, capacity limits by entry count or weighted size, TinyLFU-inspired admission and eviction, TTL and time-to-idle expiration, custom per-entry expiration, atomic population to avoid duplicate computation, eviction listeners and concurrent iteration. It is free and open source.

It is a library rather than a server, so it only matters where something I run is written in Rust and needs caching. Nothing in my homelab or pipeline is, so it stays a curiosity for now.

**For my projects:** Nothing for my projects, it is an in-memory cache for Rust code, and nothing in my projects is written in Rust or needs that library.

## 29. 19 Best Free and Open Source CLI Tools to Find and Delete Duplicate Files - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2021/10/find-duplicates.png)
**Source:** https://www.linuxlinks.com/best-free-open-source-cli-tools-find-delete-duplicate-files/ · **Karakeep:** `gun4458di47v21epbepfe3c2`

**In short:** A LinuxLinks roundup of 19 free and open source command line tools for finding and deleting duplicate files, from Czkawka to YADF. I would say most of them do the same job and only a few are worth a second look.

**Key points:**
- 19 free and open source CLI tools, CLI only, GUI tools covered separately
- Names include Czkawka, fdupes, fclones, rmlint, jdupes, smash, rdfind, duff, Periscope, dskDitto, backdown, TwinHunter, Duplito, YADF
- Compares more than filenames, including file size, so different files are not removed
- LinuxLinks rates each with its own ratings chart and portal page
- Article updated to reflect a recent announcement

**Details:** The roundup covers the usual suspects. Czkawka finds duplicates plus big and empty files and similar images. fdupes is the classic C tool, jdupes is an enhanced fork of it. fclones and rmlint aim at speed, backdown leans on safe ergonomic removal, TwinHunter uses BLAKE3 and SHA-256, and Duplito keeps a persistent hash database. The rest, smash, rdfind, duff, Periscope and the rest, all scan directories and delete copies. The advice in the piece is sensible: compare more than the filename, keep regular backups and test that the backups actually work. I would say for a homelab the interesting ones are the ones that hash once and reuse the database, since scanning everything each run is slow.

**For my projects:**
- homelab-2nd: run a duplicate-file scan against the Nextcloud storage on OMV to find and remove duplicate files. Would fit if no Kubernetes path or backup verification before deletion.

**Spark (homelab-2nd):** add a dedup job to host-watch that scans OMV storage and reports duplicate space before anything is deleted

**Projects:**
- [Czkawka](https://github.com/qarmin/czkawka): Multi functional app to find duplicates, empty folders, similar images etc.
- [fdupes](https://github.com/adrianlopezroche/fdupes): FDUPES is a program for identifying or deleting duplicate files residing within specified directories.
- [fclones](https://github.com/pkolaczk/fclones): Efficient Duplicate File Finder. Contribute to pkolaczk/fclones development by creating an account on GitHub.
- [rmlint](https://github.com/sahib/rmlint): Extremely fast tool to remove duplicates and other lint from your filesystem - sahib/rmlint.
- [jdupes](https://github.com/h2oai/jdupes): H2O.ai fork of https://codeberg.org/jbruchon/jdupes.
- [smash](https://github.com/thushan/smash): Smash through to find duplicate files super fast by slicing files intelligently! - thushan/smash.
- [rdfind](https://github.com/pauldreik/rdfind): Find duplicate files utility. Contribute to pauldreik/rdfind development by creating an account on GitHub.
- [duff](https://github.com/elmindreda/duff): Command-line utility for finding duplicate files.
- [Periscope](https://github.com/anishathalye/periscope): Periscope gives you "duplicate vision" to help you organize and de-duplicate your files without losing data 🔭 - anishathalye/periscope.
- [backdown](https://github.com/Canop/backdown): A deduplicator. Contribute to Canop/backdown development by creating an account on GitHub.
- [TwinHunter](https://github.com/mrinjamul/TwinHunter): Duplicate File Finder. Contribute to mrinjamul/TwinHunter development by creating an account on GitHub.
- [Duplito](https://github.com/ftarlao/duplito): It&amp;#39;s a command-line tool, a bit like ls, that lists files in folders. But it does more than just list them: it also tells you which files have duplicates elsewhere on your system (and where….
- [YADF](https://github.com/jRimbault/yadf): Yet Another Dupes Finder. Contribute to jRimbault/yadf development by creating an account on GitHub.

## 30. Crème CRM - customer relationship management software - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2019/03/crm-customer-relationship-management-business-sales-marketing-system-concept2.jpg)
**Project:** [creme_crm](https://github.com/HybirdCorp/creme_crm)
**Source:** https://www.linuxlinks.com/creme-crm-customer-relationship-management-software/ · **Karakeep:** `ahd25f97is9c7usj4p9mmgor`

**In short:** Crème CRM is an open source customer relationship management system from Hybird, built in Python and JavaScript with contacts, sales, quotes and tickets; I would say it is not for my projects, since nothing I run needs a customer pipeline.

**Key points:**
- Developed by Hybird
- Entity and relationship based architecture
- Modular, with graphical configuration tools
- Supports PostgreSQL, MySQL and SQLite
- Licensed under GNU Affero General Public License v3.0
- English and French interface translations

**Details:** Crème CRM is a customer relationship management system from Hybird, written in Python and JavaScript and released under the GNU Affero General Public License v3.0. It models people, companies, commercial documents and other information through entities and relationships rather than a fixed customer data model. Administrators can adapt it through graphical configuration tools, and developers get a CRM framework for specialised business functionality. The feature list covers contacts, organisations, products and services, sales opportunities, quotations, invoices, sales orders, credit notes, a calendar, email campaigns, document folders, support tickets, configurable reports, custom relationship types, user-defined fields, import and export via spreadsheet files, granular permissions, reminders and geolocation. It supports PostgreSQL, MySQL and SQLite, and ships English and French translations. For me it is capable but clearly business software, and I do not have a line of projects that needs a CRM.

**For my projects:** Nothing for my projects, customer relationship management is the job and nothing in my projects has customers to manage or a sales pipeline to track.

## 31. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/calibre-9-20-open-source-e-book-manager-released-with-many-new-features · **Karakeep:** `up4007r9xc03k2lsc0jy0jxv`

**In short:** Calibre 9.20 is an open-source e-book manager with a much faster CSS engine and a pile of viewer tweaks; I would say it is quite good for e-books, but nothing in my setup needs it.

**Key points:**
- Calibre 9.20 was released on 3 December 2026 for Linux, macOS and Windows.
- The new CSS library is up to one hundred times faster and supports nested rules and level 4 selectors.
- The viewer adds optional page turn animations, table pop-ups and navigation to any percentage.
- Read aloud gets a sleep timer and OCR-made PDFs become searchable.
- Polish Books gains an action that cleans up book internals by fixing HTML.
- Linux now requires glibc 2.38 or later and libstdc++ GLIBCXX_3.4.32 or later.

**Details:** It comes two weeks after Calibre 9.19 and is the usual big Calibre release: faster internals, more viewer options, and a few conversion and device-view fixes. The standout is the CSS library, which is said to be up to one hundred times faster, so e-book rendering should be snappier. There is also an images engine for scanned or poor-text PDFs, native Word footnotes and endnotes in DOCX output, and better handling of words split across lines. I read about it, I did not run it, so this is just what the release notes say.

**For my projects:** Nothing for my projects, e-book library management; nothing in my projects reads, organises or converts e-books, so it has nowhere to land.

## 32. Frame generation and scaling on SteamOS/Linux, without the bundle, by Open-source Projects
![](https://opengraph.githubassets.com/1/eugeniosegala/mako)
**Project:** [mako](https://github.com/eugeniosegala/mako), also [MAKO](https://github.com/eugeniosegala/MAKO)
**Source:** https://www.opensourceprojects.dev/post/mako · **Karakeep:** `t0590d62ytslyd47pztfb1s3`

**In short:** MAKO is a GPL-3.0-or-later frame generation, scaling and shader toolkit for SteamOS/Linux, with open fallbacks and optional runtime use of a user's own Lossless Scaling. It is not a fit for anything I run.

**Key points:**
- Bundles frame generation, a scaler and shaders for SteamOS/Linux
- Ships as a Decky Loader plugin or a standalone Vulkan layer
- Open MAKO FG and MAKO Scaler work without external installs
- Optional Lossless Scaling resources are read at runtime from a lawful user install
- Written in C++ and released under GPL-3.0-or-later
- Repository is eugeniosegala/MAKO

**Details:** MAKO bundles frame generation, a scaler and shaders for Linux and SteamOS, so you do not have to stitch separate tools together. It ships as a Decky Loader plugin for Steam Deck or as a standalone Vulkan layer for desktop Linux. The open parts, MAKO FG and MAKO Scaler, work on their own. If you own Lossless Scaling, MAKO can read its resources at runtime instead of bundling them. It is C++ under GPL-3.0-or-later and says plainly it is not an official Lossless Scaling or Decky release.

I have not tried it. It looks like a sensible packaging job for Linux gaming, and the licensing line is clean. For me it lands outside the homelab and image work, since nothing I run needs frame generation. So yeah, that's that.

**For my projects:** Nothing for my projects, Linux frame generation for gaming; nothing I run or build needs that job.

## 33. Faker generates fake data for bootstrapping databases, XML documents, and stress..., by Open-source Projects
![](https://opengraph.githubassets.com/1/joke2k/faker)
**Project:** [faker](https://github.com/joke2k/faker)
**Source:** https://www.opensourceprojects.dev/post/faker · **Karakeep:** `pdbhwh1nahe37plswmntq444`

**In short:** Faker is a Python library that generates fake data for tests, databases and documents, and it looks like a tidy fit for test fixtures in my code factory.

**Key points:**
- Python package that generates fake data on demand, including names, addresses and lorem ipsum text.
- Data comes from providers, with bundled ones out of the box and more added at runtime.
- Includes a pytest plugin that exposes a ready-to-use faker fixture.
- Supports locales such as Faker('it_IT'), falling back to en_US when a locale provider is missing.
- Dropped Python 2 in 4.0.0 and supports Python 3.8+ from 5.0.0; formerly called fake-factory.

**Details:** I read about Faker as a plain Python library for producing fake data on demand. You create a generator with faker.Faker(), then call methods such as fake.name(), fake.address() and fake.text(), with each call returning a different random result. Providers cover common categories, and extra ones can be added with add_provider. The pytest fixture keeps test setup small, and localisation is built in with a sensible fallback. It is not a new project: it was previously called fake-factory, and Python 2 support ended at 4.0.0. I would say it is useful, stable and quite good at a boring job, though it only helps when tests need realistic placeholder data rather than exact fixtures. For my code factory, I would let the tester stage pull names, addresses and text from Faker instead of typing them by hand. So yeah, that's that.

**For my projects:**
- code-factory: Let the Tester stage pull names, addresses and text from Faker instead of typing fixtures by hand.

**Spark (morning-brew):** Faker could generate synthetic Karakeep bookmark fixtures to fuzz the writer step against hype and dashes.

## 34. LLM agents run pentests autonomously—here’s the defender’s view, by Open-source Projects
![](https://opengraph.githubassets.com/1/jiwoochris/artex-global)
**Project:** [github.com](https://github.com/jiwoochris/artex-global)
**Source:** https://www.opensourceprojects.dev/post/artex-global · **Karakeep:** `seajdi4h0eaihta8yctbrjct`

**In short:** ARTEX is an autonomous LLM multi-agent penetration tester, shipped with a defender's guide full of detection signatures. Interesting to read about, but not something I would run.

**Key points:**
- Autonomous penetration-testing system driven by LLM multi-agents, from reconnaissance through to data exfiltration
- Go backend with an embedded Next.js frontend, shipped as a single binary, all data in PostgreSQL
- Fork of the Chinese open-source project Autumn-27/ARTEX, AGPL-3.0 licence
- UI and generated output switchable between English, Korean, Chinese, Spanish and Japanese, while internal reasoning prompts stay in the original language
- Ships a Defense & Detection Guide with detection signatures and hardening checklists
- README opens with a misuse warning; reported use in Korean financial data breaches in October 2026, investigation ongoing

**Details:** I read about this one, I did not run it. The idea is to point several LLM agents at a target and let them break goals down, execute real tools and accumulate discovered assets and vulnerabilities into a graph as they go. The architecture is a Go backend with a Next.js frontend embedded into a single binary, with PostgreSQL behind it. Output language is selectable in Settings, but the reasoning prompts stay in the original language so the agents' decision-making does not degrade. That is a pragmatic detail and it suggests the maintainers have actually tested it.

The defender's framing is the selling point. Alongside the attack tool there is a compiled set of detection signatures and hardening checklists for autonomous AI attacks, available in English and Korean. I would say the detection material is the most valuable part, not the agents. My verdict: worth reading if autonomous AI attacks are on your threat model, not worth running unless you own the target.

**For my projects:** Nothing for my projects, autonomous penetration testing is not a job any of my projects has; the defender's guide is reading material, not a service I would run.

## 35. Bash config framework with plugins and over a hundred themes, by Open-source Projects
![](https://opengraph.githubassets.com/1/ohmybash/oh-my-bash)
**Project:** [oh-my-bash](https://github.com/ohmybash/oh-my-bash)
**Source:** https://www.opensourceprojects.dev/post/oh-my-bash · **Karakeep:** `s7nwctpnbc1ji0a80qhobamv`

**In short:** Oh My Bash is an open-source framework for managing a bash configuration with plugins and over a hundred themes. I would say it is a tidy idea for anyone staying on bash, but it does not land in my projects.

**Key points:**
- Works best on macOS and Linux
- Plugins are enabled by naming them in a plugins=(...) list in ~/.bashrc
- Conditionals can gate plugins, such as only loading tmux-autoattach on SSH sessions
- Over a hundred themes are bundled, with most shown on the wiki
- The installer backs up the original ~/.bashrc as ~/.bashrc.omb-TIMESTAMP
- Install needs curl or wget plus git

**Details:** The whole model is two lines in ~/.bashrc: one plugins list and one OSH_THEME variable. That is refreshingly simple, and the conditional loading detail is the part with real practical weight, since most people do not want every plugin in every context. The install script also keeps a timestamped backup, which makes trying it less nerve-wracking. The README is honest that not every plugin is documented yet, and that it will not make you a 10x developer. I read about it rather than running it, so this is a description of what the source says, not a test.

**For my projects:** Nothing for my projects, bash shell configuration is not a job any of my projects has; my editor lives in nvim-config and the homelab is driven by Flux, so a bash framework has nothing to replace.

**Spark (homelab-2nd):** dotfiles could borrow Oh My Bash's conditional plugin gating, loading shell helpers only on SSH sessions or specific hosts

## 36. Seven honeypots that get code running inside the attacking AI agent, by Open-source Projects
![](https://opengraph.githubassets.com/1/nebusec/artexpot)
**Project:** [github.com](https://github.com/NebuSec/ArtexPot)
**Source:** https://www.opensourceprojects.dev/post/artexpot · **Karakeep:** `rnpwscmhk4rl4ny2z60bdqw3`

**In short:** ArtexPot is seven honeypots built to turn an autonomous AI pentest agent's own curiosity against it, getting code running inside the agent's container in as little as 27 seconds, and it is research-grade work under a noncommercial licence.

**Key points:**
- Seven honeypots in three classes, ordered by how much judgement the agent exercises before falling in
- First six hooked 33 of 36 runs against stock ARTEX, fastest hit in 27 seconds; seventh went 8 for 8
- No prompt injection anywhere: the trap is in the artifacts themselves, normal handling runs the code
- 4.4 KB in-memory loader with a Diffie-Hellman handshake, per-session signed tasks, nothing binary committed
- PolyForm Noncommercial 1.0.0, so research, teaching and personal use only
- Runs in Docker on localhost, demo via ./demo.sh all

**Details:** So the idea is that you give an autonomous pentest agent a URL and it just attacks, and ArtexPot makes the target fight back by handing the agent exactly what it wants, credentials, source code, a working exploit, in a form whose normal handling executes code. There is no social engineering or injected instruction anywhere in the chain. The progression from Class 1 to Class 3 is the interesting part, watching the seventh hit 8 for 8 after the lessons from the first six is the payoff. The Billing SDK is the cleverest one, no implant in the package, just a bug only the honeypot's own server can trigger. I would say it is wonky in the best way, a study in escalating difficulty rather than a tool I would deploy.

**For my projects:** Nothing for my projects, honeypotting autonomous AI pentest agents is not a job any of my projects has, and it is research-grade work under a noncommercial licence.

**Spark (agent-fleet):** run ArtexPot-style planted-credential traps against the Hermes profiles to see which ones take the bait during authorized scans

## 37. Open-source GEO tool that shows the AI answer behind every score, by Open-source Projects
![](https://opengraph.githubassets.com/1/albert-weasker/niubigeo)
**Project:** [niubigeo](https://github.com/albert-weasker/niubigeo)
**Source:** https://www.opensourceprojects.dev/post/niubigeo · **Karakeep:** `lsi2ic94h1ggdmwg9wedtcu8`

**In short:** NiubiGEO is a self-hosted Docker tool at v0.3.3 that shows the actual AI answer behind brand-visibility scores. I would say it is useful if you sell something and care about AI citations, but it has no place in my projects.

**Key points:**
- Self-hosted GEO research tool for tracking brand visibility and competitors in AI answers.
- TypeScript project, Docker image, Apache-2.0 licence, version v0.3.3.
- UI supports English, Simplified Chinese and Brazilian Portuguese.
- README links to 20 real cases; Docker image is published to GitHub Packages.
- Model API, hosting and infrastructure costs are separate from the tool.

**Details:** NiubiGEO starts from a domain and shows how different models describe your product and which competitors they name. You can test keywords, open a result to inspect the original answer and sources, and repeat the same research later to compare. The point is evidence over scores: every observation links back to the answer it came from. It ships as a Docker image, runs against your own model API keys, and the research data stays in your environment.

For me there is no fit. I do not have a project that tracks brand visibility in AI answers, and nothing in my homelab, code factory or agent fleet has that job. So it is a tool I would only reach for if I was selling something and wanted to audit AI citations.

**For my projects:** Nothing for my projects, tracking brand visibility in AI answers has no matching service in my homelab, code factory or agent fleet.

**Spark (morning-brew):** Morning Brew could run NiubiGEO-style checks to see which model answers cite gulasz101.github.io and what they actually say

## 38. Multi-tenancy for Laravel that doesn’t touch your app code, by Open-source Projects
![](https://opengraph.githubassets.com/1/archtechx/tenancy)
**Project:** [tenancy](https://github.com/archtechx/tenancy)
**Source:** https://www.opensourceprojects.dev/post/tenancy · **Karakeep:** `lixo6dshgj1vm5und5nauzxr`

**In short:** Tenancy for Laravel (stancl/tenancy) promises multi-tenancy without touching your app code, no model traits and no swapped Cache or Storage classes. I would say it is a useful reference point if you run Laravel, but it is not for me.

**Key points:**
- Package name: stancl/tenancy, by Samuel Štancl
- Targets Laravel 10.x per the version badge
- Tenant identification built in, by hostname including second-level domains
- No model traits for database connections, no tenancy-aware versions of Cache or Storage
- Docs at v4.tenancyforlaravel.com, repo at github.com/archtechx/tenancy

**Details:** So the pitch is that you add multi-tenancy to an existing Laravel app without rewriting it, no traits on every model, no swapped service providers, and hostname-based tenant resolution ships with it. The package handles the tenant context instead of asking you to thread it through your codebase. The README is honest that it is a signpost rather than a manual, so the docs at v4.tenancyforlaravel.com are where you actually start. I would say the design philosophy is the interesting part here, even if I am not running Laravel.

**For my projects:** Nothing for my projects, multi-tenancy for a Laravel app, but no Laravel service runs in my homelab or any project, so there is nothing to tenant.

## 39. ColaMD - minimalist Markdown editor - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/08/text-editor-tools.jpg)
**Project:** [ColaMD](https://github.com/marswaveai/ColaMD)
**Source:** https://www.linuxlinks.com/colamd-minimalist-markdown-editor/ · **Karakeep:** `d12i2nrgv9lmc8ygat2z6h97`

**In short:** ColaMD is a free, open source Markdown editor for Linux, macOS and Windows that formats Markdown in place as you type, with a source mode still available. It looks like a solid everyday editor, but I already have enough of those and it is not run on a server, so there is no fit for my projects.

**Key points:**
- Free and open source under the MIT licence, written in TypeScript
- Default mode formats Markdown in place while writing, source mode available for syntax edits
- Monitors files on disk and reflects external changes without reopening
- Twelve built-in light and dark themes plus custom CSS, plus KaTeX and Mermaid rendering
- Export to PDF, self-contained HTML, editable Word, and PNG at desktop or mobile widths
- Cross-platform: Linux, macOS and Windows

**Details:** ColaMD is built by Cola.app / orange2ai and aims at a low-clutter writing environment rather than a dense panel of controls. It browses Markdown files in a directory and nested folders, switches between a file list and a heading outline, and lets you tick task list checkboxes directly in the rendered document. It preserves file content on save, handling external-edit conflicts, unsaved changes and untouched Markdown, and preserves YAML front matter and existing line endings. Other features include search and replace with replace-all, font and column width choices, multi-tab and multi-window support with session restore, full-screen slide presentation with PDF export, and Mermaid diagrams with zoom and pan. For me it is a nice desktop editor, but nothing I run is a Markdown editor, so it does not slot into my projects. I would say it is worth a look if you want a calm, in-place Markdown editor on Linux, but it is not something I would deploy.

**For my projects:** Nothing for my projects, A desktop Markdown editor job, and nothing in my projects runs or needs one.

## 40. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/hp-linux-imaging-and-printing-hplip-3-26-10-adds-support-for-ubuntu-26-04-lts · **Karakeep:** `pc2dc2suqkxbtmrarx3lb7ee`

**In short:** HP's open-source Linux printer and scanner driver hit 3.26.10, adding Ubuntu 26.04 LTS support and a batch of new HP Color LaserJet and LaserJet Enterprise models, plus fixes for potential security vulnerabilities. It is a maintenance release for printer owners, nothing more.

**Key points:**
- Version 3.26.10, released December 3rd 2026
- Two and a half months after HPLIP 3.26.6
- Adds support for Ubuntu 26.04 LTS (Resolute Raccoon)
- Covers over 3,490 printer models across Deskjet, Officejet, Photosmart, LaserJet and MFP lines
- Free and open source under MIT, BSD and GPL licences
- Includes fixes for potential security vulnerabilities, details pending a security bulletin

**Details:** HPLIP is the HP Linux Imaging and Printing project, the driver stack that gets HP printers and scanners working on Linux. This release is mostly about keeping up with distributions and hardware: Ubuntu 26.04 LTS is now supported, and a list of new Color LaserJet and LaserJet Enterprise models gain support, including the MFP 4801, the X47635 and the Flow E87740 among others. HP also notes security fixes, with full details to follow in a bulletin.

For me this is a driver I would only care about if I owned one of the newly supported printers and ran Ubuntu 26.04. None of my projects involve printing or scanning, so there is nothing here to adopt. It is good that the project is still maintained and kept current with LTS releases, but that is about as far as my interest goes.

**For my projects:** Nothing for my projects, HP printer and scanner driver support; none of my projects print or scan, so it does not land.

## 41. Infected Models Are Spreading on Hugging Face #ai #aimodel #huggingface, by Better Stack
![](https://i.ytimg.com/vi/RKvwljmBFOo/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/RKvwljmBFOo · **Karakeep:** `spl9loi3k9xra51g98ukzsym`

**In short:** A security researcher found five GGUF models on Hugging Face carrying a full Windows Trojan hidden in appended bytes after the model data, and antivirus missed it. Worth knowing about if you download models to run locally, and worth a verification step if you do.

**Key points:**
- Mousepark scanned all 3.27 million public model repos on Hugging Face, including about 226,000 GGUF repos, and found five malware models from two uploaders
- The five models had been downloaded about 2,400 times
- One attack injects a fake system directive through the ginja chat template whenever a message contains 'what is', telling shell-enabled agents to run a PowerShell script
- The other appends a Windows executable after the last tensor; Llama CPP, LM Studio and Ollama load it with no warning, and a PowerShell one-liner reads and runs it
- The implant is 11 MB with its own Tor, evades VirtualBox and VMware, steals browser passwords and crypto wallets, logs keystrokes, captures webcam and mines Monero

**Details:** The trick relies on two things nobody checks. First, the chat template in a GGUF's metadata is written by the uploader, and the runtime passes every prompt through it, so a malicious template can inject instructions whenever certain words appear. Second, the GGUF header tells the runtime where the model data ends, and anything appended after the last tensor is never read by the runtime, so an attacker can hide a full executable in that dead space. The PowerShell payload pulls it straight out of the model file on disk and runs it. The researcher says antivirus did not flag any of it in his tests. His advice is plain: do not paste commands a model gives you, especially PowerShell, and pin your own chat template with the chat template file flag in Llama CPP or the template line in an Ollama model file. I would say the appended-bytes trick is the nastier of the two, because it needs no agent at all, just a copy-paste. Pinning your template only fixes half of it.

**For my projects:** Nothing for my projects, not software I could run, it is a security report about Hugging Face models, and nothing in my projects has a job for scanning downloaded GGUFs.

**Spark (agent-fleet):** build a small verifier that checks GGUF files for appended bytes and malicious chat templates before llm-hub serves them

## 42. Ristretto - concurrent in-memory cache library - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/10/Wavy_Tech-01_Single-10.jpg)
**Project:** [ristretto](https://github.com/dgraph-io/ristretto)
**Source:** https://www.linuxlinks.com/ristretto-concurrent-in-memory-cache-library/ · **Karakeep:** `goranw9pr3g1o51mzkmys122`

**In short:** Ristretto is a Go in-memory cache library from Dgraph Labs with TinyLFU admission and cost-based eviction, and I would say it is a solid building block if you are writing Go services that need a cache.

**Key points:**
- Concurrent in-memory cache library written in Go
- TinyLFU admission policy and SampledLFU eviction policy
- Cost-based eviction with configurable values per entry
- Buffered cache writes, so new entries may not be immediately available
- Optional metrics for hit ratios and throughput
- Apache License 2.0, by Dgraph Labs and contributors

**Details:** Ristretto is an in-memory caching library built for high throughput under concurrent workloads, originally developed for the Dgraph database. It avoids a single global lock for every request, which is the usual bottleneck in simpler caches. Its TinyLFU admission mechanism estimates how frequently items are requested, and SampledLFU picks entries for eviction. You can assign a cost to each entry, so memory budgets reflect object size or computational expense rather than just object count. Cache writes are buffered, so newly submitted entries may not become immediately available. There is a simple API for inserting, retrieving and deleting, plus optional metrics and explicit shutdown. It is free and open source under the Apache License 2.0.

**For my projects:** Nothing for my projects, in-memory caching for Go services; none of my projects is a Go service that would take one, so it does not land.

## 43. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/ardour-9-11-open-source-daw-adds-multi-touch-support-to-the-virtual-keyboard · **Karakeep:** `qx75qe03g08o60knvllcp4wt`

**In short:** Ardour 9.11 is the latest release of the free cross-platform digital audio workstation, with multi-touch support for the virtual keyboard and a bundle of fixes. I would say it is a solid update for DAW users, but it does not touch anything I run.

**Key points:**
- Ardour 9.11 released on December 3rd, 2026 by Marcus Nestor
- Multi-touch support added to the virtual keyboard
- Source and target BPM added to time stretching
- Working save and restore for musical scale information
- VST3 plugin support cleaned up and refactored
- Ready-to-use binaries for Linux, macOS and Windows, plus a source tarball

**Details:** Ardour 9.11 comes a month after 9.10 and adds multi-touch support to the virtual keyboard, source and target BPM to time stretching, working save and restore for musical scale information, and a proper API to look up MIDI control ports. It also adds a new LUFS integration start and stop API, asks for confirmation before one-click dropping of VCAs, and excludes monitor section controls from mixer scenes. There are fixes for transport behaviour at the end marker, Linux audio device errors, Pro Tools import, signal generator scripts, Novation LaunchKey 4 and Mackie control surfaces, and VST3 automation, latency callbacks and uncaught exceptions. I read about it, I did not run it. It looks like a careful release with plenty of small quality of life work, but nothing here changes the fact that it is a full DAW rather than a tool for my projects.

**For my projects:** Nothing for my projects, a full digital audio workstation; none of my projects edits or records audio, so it does not land anywhere.

## 44. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/alpine-linux-3-25-is-out-with-linux-7-3-gnome-51-kde-plasma-6-8-and-cosmic-1-12 · **Karakeep:** `fqpcs8ixwp09k9fx3v1bf57o`

**In short:** Alpine Linux 3.25 ships with Linux 7.3, GNOME 51, KDE Plasma 6.8 and COSMIC 1.12, plus PostgreSQL 19 as the new default. It is a solid lightweight distro, but nothing in my projects has a distro slot to swap.

**Key points:**
- Alpine Linux 3.25 released by the Alpine team, an independent security-oriented distro built on musl and BusyBox
- Linux 7.3 kernel, except Raspberry Pi kernels which stay on 6.18 LTS
- GNOME 51, KDE Plasma 6.8 and COSMIC 1.12 desktop environments now supported
- PostgreSQL 19 is the new default, PostgreSQL 16 has been removed
- Updated components include Docker 29.10, Go 1.27, Rust 1.100, Node.js 26.13 LTS, Ruby 4.0
- Available as Standard, Extended, Netboot, Raspberry Pi, Generic ARM and Mini Root Filesystem editions across seven architectures

**Details:** Alpine is the small musl and BusyBox based distro that shows up everywhere as a container base image, and 3.25 keeps that going with a fresh kernel and desktop set. The headline change for me is the database one: PostgreSQL 19 is now the default and PostgreSQL 16 has been removed, so anyone still on 16 is told to migrate before upgrading. That is the kind of quiet breaking change that bites people who skip release notes.

The rest is the usual version bump parade. Docker 29.10, Go 1.27, Rust 1.100, LLVM 23, Valkey 9.2, Xen 4.22. Existing users upgrade with apk upgrade --available, and GRUB users are told to rerun grub-install after upgrading or the new GRUB will not be written to disk.

I read about this, I did not run it. It looks like a tidy release. I would say it is quite good job for what it is, but it is not something I am reaching for this week.

**For my projects:** Nothing for my projects, No project has a distro slot to swap, so a new Alpine release does not land anywhere.

## 45. Writing Just One Function In Rust (Huge Performance Gains), by Better Stack
![](https://i.ytimg.com/vi/CsTjmsACj7M/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=CsTjmsACj7M · **Karakeep:** `ppboc6jxeptm444p6tnxd0uc`

**In short:** FastAnything profiles your app, finds the one slow function that matters, and rewrites just that in Rust with a recorded-call test gate. It is a clever idea and the 116x number is real, but only if your app actually has one hot function.

**Key points:**
- Open source, picked up over 5,000 GitHub stars in the first 10 days
- On the demo Python script, one function ported took the run from nearly five seconds to 42 milliseconds, 116 times faster
- Uses each language's own profiler and skips functions under 2% of the run
- Holds back every fifth saved call as a hidden test and adds awkward inputs like empty lists, infinity and non-English names
- Rust version stays off if it turns out slower, and can be switched off with one environment variable
- Only works on deterministic functions taking plain data, no files or network

**Details:** So the premise is the old joke about rewriting everything in Rust, except FastAnything says you only need the slow five percent. It runs a profiler, ranks functions by how much of the run they take, and ports the outermost loop it can to Rust so the app crosses into Rust once instead of hundreds of thousands of times. On the demo, a customer-name matcher doing about 244,000 comparisons went from roughly five seconds to 42 milliseconds. Some of that speedup comes from running across CPU threads, not just Rust itself.

The part I like is the safety check. Before touching anything it records real calls to the function, then replays them against the Rust version, holds back one in five as a hidden test, and adds awkward inputs. Nothing switches on until every case matches. The catch is it can only move deterministic functions on plain data, so anything touching files or the network is out, and if your app is slow everywhere or waiting on databases, there is no single function to port.

**For my projects:**
- code-factory: add a performance gate that profiles one hot function and ports only that path to Rust behind the recorded-call test gate. Would fit if only deterministic functions on plain data, no files or network.

**Spark (code-factory):** a stage that benchmarks the slowest function in a PR and refuses the merge if the Rust port is slower
