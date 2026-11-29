---
date: 2026-11-28
slug: 2026-11-28-morning-brew
tags: Terminal UI, Textual Framework, Python, Hike, Markdown Browser, Bazzite, WASD Linux, Immutable Linux, KDE Plasma, Linux Gaming, Cssutils, Python Library, Document Object Model, CSS Parsing
---

Morning Brew for 2026-11-28: 29 items written from 30 hoarded bookmarks and feeds, 1 dropped after a failed retry.

### RSS

## 1. Hike - Markdown browser for the terminal - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/03/business-woman-writing-notepad-with-pen-office.jpg)
**Project:** [hike](https://github.com/davep/hike)
**Source:** https://www.linuxlinks.com/hike-markdown-browser-terminal/ · **Karakeep:** `q8gtgd5pyqpw4avywkli2ehg`

**In short:** Hike is Dave Pearson's GPL v3 terminal Markdown browser built with Python and Textual; it looks handy for reading docs in a terminal, but I do not have a Markdown browser in my projects to replace.

**Key points:**
- Terminal Markdown browser built with Python and Textual
- Free and open source under the GNU General Public License v3.0
- Developer Dave Pearson, website github.com/davep/hike
- Opens local files, URLs and README files from GitHub, GitLab, Codeberg and Bitbucket
- Supports Obsidian wikilinks, bookmarks, history, headings and YAML front matter
- Cross-platform on Linux, macOS and Windows

**Details:** Hike keeps a browsing session instead of rendering one document and exiting. You can follow links, move between local and remote documents, edit with its own editor or an external editor from VISUAL or EDITOR, and save remote copies. It also has command history, autocompletion, a table of contents, clipboard copying and configurable themes and shortcuts.

I would say it is quite good on paper for terminal reading. My doubt is that it does not close a gap I actually have: docs-mcp is an index for agents, not a reader for me, and nothing in homelab-2nd is a terminal Markdown browser today. So yeah, that's that.

**For my projects:** Nothing for my projects, a terminal Markdown browser; docs-mcp indexes documentation for agents rather than rendering Markdown for me, and no other service has that job.

## 2. WASD - Bazzite-based Linux distribution for gaming - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/04/Linux-Distributions.png)
**Project:** [wasd.run/wasd.run](https://wasd.run)
**Source:** https://www.linuxlinks.com/wasd-bazzite-based-linux-distribution-gaming/ · **Karakeep:** `ponc8424w6zman650c3fi00g`

**In short:** WASD is a Bazzite-based, gaming-focused Linux distro with KDE Plasma and an atomic update model; I would say it is a tidy Windows-migration toy, but it has no job in my homelab.

**Key points:**
- Bazzite-based, KDE Plasma, RPM package management, fixed release, x86_64 only, by Ben Martin (rowge) at wasd.run.
- Steam and Brave preinstalled; WASD Launchers handles Battle.net, Rockstar, Epic, GOG Galaxy, Ubisoft Connect and Star Citizen.
- Minecraft Java and Bedrock plus FTB, PolyMC, MultiMC and CurseForge modpack launchers.
- Atomic system images with automatic background updates and rollback, plus separate AMD/Intel and NVIDIA images.
- Dedicated games partition or drive, dual boot with Windows on a separate drive, Secure Boot via MOK enrolment.

**Details:** WASD inherits Bazzite's atomic system architecture and wraps it in a KDE Plasma desktop aimed at people moving from Windows. It keeps game libraries separate from the OS, so a reinstall should not force a redownload, and it can rebuild individual launcher environments without deleting those libraries. Updates run in the background with rollback, and there are Regular and Hardcore channels, the latter getting changes immediately. The launcher list is the usual Windows gaming set, plus Minecraft and several modpack launchers, with optional apps like Discord, OBS Studio, Heroic, Bottles, GIMP and VLC. Secure Boot is handled through MOK enrolment, and there is optional integration with third-party AI chat and coding assistants. I read about it, I did not run it, and my verdict is that it looks quite good for a gaming desktop, yet it is a desktop distro, not something I would put in the cluster.

**For my projects:** Nothing for my projects, a gaming desktop distribution is not a service I run in the cluster, and nothing in my projects needs a gaming OS.

## 3. cssutils - CSS parsing and generation library - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/11/007-css.png)
**Project:** [cssutils](https://github.com/jaraco/cssutils)
**Source:** https://www.linuxlinks.com/cssutils-css-parsing-generation-library/ · **Karakeep:** `jh9lomy430gv4aoctgh62047`

**In short:** cssutils is a Python library for parsing, changing and regenerating CSS, with a document object model for rules and declarations. I would say it is useful only if I start generating stylesheets programmatically, which I do not today.

**Key points:**
- Python library by Christof Hoeke, Jason R. Coombs and contributors, licensed GNU Lesser General Public License v3.0.
- Parses CSS from strings, local files and URLs, and represents stylesheets, rules, declarations and properties as a document object model.
- Can modify property names, values and priorities, and supports selectors, namespaces, media queries and imported stylesheets.
- Parses and manipulates @charset, @import, @media and @page rules, with CSS property validation through configurable profiles.
- Serialises modified stylesheets with configurable formatting and minification, and handles character encodings when reading and writing.
- Has partial support for CSS variables and custom properties, logs parsing errors and warnings, and ships command-line utilities.

**Details:** cssutils is the kind of library I would reach for if I needed to rewrite CSS rather than hand-edit it. It loads a stylesheet, lets you walk the rules and declarations, change a value, then write it back out with formatting or minification. It also covers @charset, @import, @media and @page, and it can validate properties against profiles. The partial CSS variables support is a bummer if that is the bit I care about, and the non-standard construct support is the part that matters for real-world stylesheets. I read about it, I did not run it, so I cannot say how strict it is on modern CSS. For my homelab web apps and the marmite site I still edit CSS by hand or let the framework handle it, so there is no slot for it yet. So yeah, that's that.

**For my projects:** Nothing for my projects, CSS parsing and generation is not a job any of my projects has today, since I edit CSS by hand or let frameworks handle it.

## 4. 10 Useful Free and Open Source Linux WhatsApp Clients - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/07/008-chat.png)
**Projects:**
- [WhatSie](https://github.com/keshavbhatt/whatsie): Feature rich WhatsApp Client for Desktop Linux
- [nchat](https://github.com/d99kris/nchat): Terminal-based messaging client for Linux and macOS with Telegram, WhatsApp and Signal support
- [ZapZap](https://github.com/rafatosta/zapzap): WhatsApp desktop application written in PyQt6 + PyQt6-WebEngine
- [Karere](https://github.com/tobagin/karere): Gtk4 Whatsapp client
- [whatscli](https://github.com/normen/whatscli): A command line interface for WhatsApp
- [Whatsit](https://github.com/devlinman/whatsit): Qt6-Webengine based Whatsapp web Desktop client for Linux
- [ElecWhat](https://github.com/piec/elecwhat): Simple desktop WhatsApp client for Linux
- [Whatevr](https://github.com/codelif/whatevr): A Linux-first native WhatsApp Client
- [WhatsApp Desktop](https://github.com/oOthkOo/whatsapp-desktop): Unofficial WhatsApp Desktop Client for OSX, Linux and Windows. Build with Electron
**Source:** https://www.linuxlinks.com/useful-free-open-source-linux-whatsapp-clients/ · **Karakeep:** `ez1z88f2p9nit7izoyi066gl`

**In short:** A roundup of ten free and open source Linux clients for WhatsApp, mostly wrappers and web clients. I would say none of them are worth it for my setup, since WhatsApp is not a service I run.

**Key points:**
- Lists ten clients: WhatSie, nchat, ZapZap, Karere, whatscli, Youp, Whatsit, ElecWhat, Whatevr and WhatsApp Desktop.
- All are unofficial clients for the proprietary WhatsApp service.
- Some are terminal or TUI clients, others are Qt, GTK4, Electron or web wrappers.
- LinuxLinks notes Zapfast was missing and ZapZap was initially rejected over AI usage.
- The page carries a Minisforum Black Friday ad and comment discussion, not benchmark data.

**Details:** This is a LinuxLinks roundup, updated 28 November 2026, of free and open source Linux clients that let you use WhatsApp. The list names ten: WhatSie, nchat, ZapZap, Karere, whatscli, Youp, Whatsit, ElecWhat, Whatevr and WhatsApp Desktop, ranging from terminal tools to native GTK4 and Qt wrappers. It is useful as a catalogue, but the substance is that every option is an unofficial front end to a proprietary service. I would say it is not worth it for me, because none of these replace anything I already run; Mattermost is my chat and I do not have a WhatsApp-shaped gap.

**For my projects:** Nothing for my projects, an unofficial WhatsApp client does not land, because WhatsApp is not a service I run and Mattermost already covers chat.

## 5. NVIDIA’s 96GB GPU Has 4 Cheaper Cards to Beat, by Alex Ziskind
![](https://i.ytimg.com/vi/TX-9duOkdIg/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=TX-9duOkdIg · **Karakeep:** `ajlodm3oivqpym366yqpc68a`

**In short:** Alex Ziskind benchmarks five RTX Pro Blackwell cards from 16 to 96 GB on LLMs, LTX video and coding agents. I would say the 4500 is the sensible stop for one developer, and the 96 GB card only earns its keep for a crowd.

**Key points:**
- Five cards tested: RTX Pro 2000 16 GB, 4000 24 GB, 4500 32 GB, 5000 48 GB, and 6000 96 GB.
- Qwen 3.8 27B uses 16.6 GB at 4 bits, so it does not fit on the 16 GB card; it ran at 12.9 tokens/s there with CPU help, 32.3 tokens/s on the 4000, and about 80 tokens/s on the 6000.
- The 4500 finished all nine LTX 2.5 clips, including 1080p at 20 seconds in almost nine minutes, and ran the 27B model at 8 bits on the GPU.
- For 64 concurrent users, the 4500 had 24.2 seconds to first token on the 27B model, while the 6000 had 2.3 seconds.
- Agent Headroom on a 9B model gave 2 agents on the 2000, 5 on the 4000, 9 on the 4500, 16 on the 5000, and 38 on the 6000.
- Power efficiency landed at 0.76 to 0.79 tokens per joule on the first four cards for 9B chat, and 0.51 on the 6000.

**Details:** Unfortunately the 96 GB card did not unlock a single new model in the single-user tests, because there was nothing between 32 and 48 GB to fill. The 4500 is the first card that finishes the whole LTX 2.5 assignment, and it uses the least energy per finished clip. The 5000 is a bit of a bummer for one developer: the same model set, 30% faster prompt processing and 44% faster answer writes, but still nothing new, and the 72 GB version is hard to get and pricey. Where the bigger cards pay off is a crowd. The 6000 drops time to first token from 24.2 seconds to 2.3 seconds on the 27B model for 64 users, and Agent Headroom goes from 9 agents to 38. The cost is energy: 0.51 tokens per joule against 0.76 to 0.79 on the smaller cards, and the 6000 uses the most energy per finished clip. So yeah, for one developer, I would say stop at the 4500. This time I can call it a day.

**For my projects:** Nothing for my projects, local model serving is already llm-hub and gpu-embedding on Ollama, and these are physical GPUs rather than software I can run.

**Spark (ideogram4-local):** add a small model-fit calculator that estimates which RTX Pro card can run a given ComfyUI checkpoint and workflow in 64 GB unified memory

## 6. https://www.youtube.com/watch?v=n8_NhQvsfMY, by Hardware Haven
![](https://i.ytimg.com/vi/n8_NhQvsfMY/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=n8_NhQvsfMY · **Karakeep:** `xl7em2x44waswl9aogexazuz`

**In short:** A $56 open-air chassis for up to 28 drives, built into a working NAS in the video; cheap and roomy, but exposed, heavy and awkward to move.

**Key points:**
- 28-drive open frame case bought for $54 plus $2 shipping, so $56 in total.
- Top rack holds 24 3.5 inch drives, with room for four more at the bottom and two 2.5 inch drives.
- Supports EATX boards, an ATX power supply, full-size PCIe cards and two 120mm fans.
- The build used an Intel Core i3, 32GB DDR3 ECC, a SAS HBA, an Intel 10GbE card and a 750W supply.
- The frame stayed mostly rigid with all drives in, but it is heavy, awkward and fully exposed.

**Details:** Hardware Haven assembles a 28-drive open air case into a NAS. The case cost $54 plus $2 shipping, so $56, and supports EATX motherboards, an ATX power supply, full-size PCIe cards and two 120mm fans. The top racks hold 24 3.5 inch drives, with four more at the bottom and two 2.5 inch drives. The build pulled an Intel Core i3, 32GB DDR3 ECC, a SAS HBA and an Intel 10GbE card from an old TrueNAS box, with a 750W supply.

The frame is open, so everything is exposed, and it is heavy and awkward to move. The instructions are small and led to a few assembly mistakes, including reversed crossbars and swapped power supply and PCIe bracket positions. Once corrected, the frame felt much more rigid, and the drives were easy to swap. The fans come off easily too. It is not a tidy case, and I would not put it where a toddler or a bumped cable could cause trouble. Still, for a budget storage box with lots of drives, it looks like it works.

**For my projects:** Nothing for my projects, a 28-drive open-air NAS chassis is hardware, not software I could run, so nothing in my projects has that job.

## 7. Libreboot Bans Then Unbans AI, by Brodie Robertson
![](https://i.ytimg.com/vi/dFigChd9Y7s/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=dFigChd9Y7s · **Karakeep:** `qxbu8u8dca111mz0vnrkwla5`

**In short:** Libreboot is a Coreboot fork that went from an outright AI ban to an AI slop reduction policy in about a month. I would say the reversal is honest, but the stance is still all over the place.

**Key points:**
- Libreboot is a fork of Coreboot, with more openness and fewer binary blobs as the main difference.
- About a month ago it added an anti-AI policy; about three days ago the same author deleted it.
- The deletion was replaced by an AI slop reduction policy, not a return to unrestricted AI use.
- The maintainer says the ban was unenforceable and that he will still prefer human-made work.
- The policy argues AI de-skills developers and calls current generative AI 'weapons of mass intellectual destruction'.

**Details:** Libreboot sits next to Coreboot as the more open fork, but it has already made some of the same compromises on binary blobs. The story here is the policy whiplash: an outright ban on AI contributions, then a deletion a few weeks later, then a softer AI slop reduction policy. The ban lasted about a month, which that's short. The maintainer still thinks AI is bad for skill and says he will reject most AI generated patches, but he also admits the ban was unenforceable and that he will make exceptions rather than fight the whole world. I would say that is a more realistic position than the original ban, even if the rhetoric is still heavy. The video is mostly Brodie reading and reacting to the policy text, and it ends by asking viewers where they land. For me, the useful part is watching a small maintainer try to hold a line while packaging upstream code he cannot fully control. I would call it a bummer that the policy changed, but not a surprise.

**For my projects:** Nothing for my projects, a firmware and bootloader job, and none of my projects runs or needs one.

**Spark (code-factory):** add an AI slop reduction rule to the Reviewer stage, so generated patches get rejected when they read like a policy document instead of a diff

## 8. Where to Get 24GB+ of VRAM Now That NVIDIA Pulled It?, by Kai
![](https://i.ytimg.com/vi/PWYEp_jmXHI/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=PWYEp_jmXHI · **Karakeep:** `wk40uanwk7k5kgtldq1awtj2`

**In short:** A buying-guide video on the 24GB VRAM crunch and whether to buy or rent, with a VastAI hours test. I would say the rental math is the useful part, but it is still a buying guide.

**Key points:**
- The RTX 5090 left Nvidia's US store on 16 October and the RTX 5080 followed on 30 October.
- Partners were told the 24GB RTX 5080 is not launching in January because its 3GB GDDR7 chips cost about three times the 2GB ones.
- A used RTX 3090 averages $1,510 now against $998 in May, and a used RTX 5090 is about $6,150 against $3,588 in March.
- VastAI median rates give about 7,550 hours for a 3090, 6,437 for a 4090 and 9,179 for a 5090.
- The advice is to rent under about 3 hours a day and buy over about 12 hours a day, after renting the exact model for one evening first.

**Details:** NVIDIA pulling 24GB cards was not one event. The RTX 5090 left Nvidia's US store on 16 October with no announcement, the RTX 5080 followed on 30 October, and on 10 November partners were told the 24GB RTX 5080 is not launching in January because its 3GB GDDR7 chips cost about three times the 2GB ones. Retailers then put a possible 5090 discontinuation at the start of 2027, and on 25 November another 20 to 30 per cent gaming GPU supply cut landed.

The used market is where it bites. A used RTX 3090 averages $1,510 now against $998 in May, and a used RTX 5090 is about $6,150 against $3,588 in March. The video's better point is to stop sorting by price per gig and use VastAI's live median hourly rates. On that math a 3090 at $1,510 and $0.20 an hour buys 7,550 hours, a 4090 buys 6,437, and a 5090 buys 9,179, so every card costs roughly 9 to 14 months of non-stop rental.

The advice is simple and a bit sobering. Count real GPU hours, not hopeful ones. Under about 3 hours a day, rent. Over about 12 hours a day, buy the cheapest card that passes a one-evening rental test. In between, it is a bet either way. I would say the VastAI check is the part worth keeping, but the video is still a buying guide and it cannot know my actual hours.

**For my projects:** Nothing for my projects, It is a buying guide rather than runnable software, so it does not close the cheaper-local-model gap in homelab-2nd.

**Spark (ideogram4-local):** A small cost sheet could compare the M1 Max image jobs against VastAI rental hours for a 24GB card using the video's median rates.

## 9. Attention Required! | Cloudflare, by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Project:** [channels.nixos.org](https://channels.nixos.org)
**Source:** https://9to5linux.com/nixos-26-11-zokor-released-with-gnome-51-kde-plasma-6-8-and-linux-7-3 · **Karakeep:** `fzddiwo0qyyr9osbgzzu9d0i`

**In short:** NixOS 26.11 "Zokor" ships GNOME 51, KDE Plasma 6.8 and newer kernels, and I would say it is a solid release note but not something I am installing.

**Key points:**
- NixOS 26.11, codename Zokor, released 28 November 2026, six months after 26.05.
- Powered by Linux 6.18 LTS and Linux 7.3, with Nix 2.35.
- Live ISO gets GNOME 51 and KDE Plasma 6.8.
- PostgreSQL 18 for new installs, plus modules for Brave, NordVPN, Portmaster and Moonlight Qt.
- OpenSSH now generates a hybrid ML-DSA 44/Ed25519 host key by default.
- nixexprs.tar.xz is discontinued with Nixpkgs 27.05 after 31 December 2027.

**Details:** NixOS 26.11 is the independent distro's November update, and it is a broad one. It runs on Linux 6.18 LTS and Linux 7.3, ships Nix 2.35, and puts GNOME 51 and KDE Plasma 6.8 on the live ISO. Linux 7.3 is new, which is nice, but I am not chasing kernel numbers on my hosts. I read the notes, I did not install it, and the useful bits for me are the smaller service changes rather than the desktops: PostgreSQL 18 for new installs, NaiveProxy outbounds in sing-box, and new modules for Brave, NordVPN, Portmaster and Moonlight Qt. There is also post-quantum SSH host key generation by default, systemd-boot boot counting, and Nginx options for Lua and gRPC error pages. The migration note matters too, since nixexprs.tar.xz goes away with Nixpkgs 27.05 after the end of 2027 and users pulling Nixpkgs from channels.nixos.org need to move to the zst tarball. The removals are plain: linux_hardened, linux-rt, ReiserFS and eCryptfs are gone. So yeah, it is a capable release, but I have no host OS work queued for it.

**For my projects:** Nothing for my projects, host OS distro, but my homelab runs k3s on OMV and no project line is a host OS.

## 10. TaleBook - self-hosted ebook library - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2018/05/ebook-tools-image.png)
**Project:** [talebook](https://github.com/talebook/talebook)
**Source:** https://www.linuxlinks.com/talebook-self-hosted-ebook-library/ · **Karakeep:** `srxhwf312qttg0tqv3ytwfn8`

**In short:** TaleBook is a Calibre-based self-hosted ebook library with a web reader and OPDS support. I would say it is capable but crowded, and it has no place in my projects right now.

**Key points:**
- Self-hosted ebook library built around Calibre, with a web interface for browsing and reading.
- Integrated reader converts non-EPUB formats for browser-based reading.
- OPDS catalogue support, external OPDS import, and email delivery to Kindle with format conversion.
- Multi-user accounts, social authentication, guest permissions, private books, and access-code protection.
- Automatic metadata from Douban, Baidu Encyclopedia, and Xinhua Bookstore, with Chinese and English localisation.
- BSD 2-Clause 'Simplified' licence, written in Python.

**Details:** TaleBook wraps Calibre in a web app so a collection can be browsed and read from a browser, tablet, or phone, and it supports OPDS, Kindle email delivery, and multi-user accounts. The page lists ten related ebook web apps, which tells you how crowded this space is. I like the practical bits: batch import, metadata lookup, private books, and a recycle bin. The metadata sources are Chinese services, so it makes most sense for that library shape. There is no Kubernetes path or backup story in the article, and none of my projects has an ebook catalogue line today. So yeah, it is a nice tool for someone else.

**For my projects:** Nothing for my projects, ebook catalogue and reader; none of my projects has an ebook line today.

## 11. GLM-5.4 Just Built A Loop Transformer For Massive Intelligence Boost, by Better Stack
![](https://i.ytimg.com/vi/bmfEXxak7RY/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/bmfEXxak7RY · **Karakeep:** `skiralo27j29pctto34rvmxc`

**In short:** GLM 5.4 loops part of its 78 layers to claim 2 to 3 trillion scale smarts from 750 billion parameters, and the idea is interesting while the proof is still missing.

**Key points:**
- GLM 5.4 keeps 78 layers and loops a section twice to reach 106 effective layers with no new parameters.
- ZAI says the 750 billion parameter model matches a 2 to 3 trillion parameter one.
- A small test model scored 19 to 30 on math and used up to 15% fewer thinking tokens.
- It is live on chat.z.ai, the API is coming soon, and weights are promised after safety work.
- Thinking Machines Inkling 2 loops its middle layer three times.
- Google proposed loop transformers years ago with two people behind the original transformer.

**Details:** GLM 5.4 is China's new model that tries to get more smarts out of the same 78 layers by looping a section of them twice, so a 750 billion parameter model gets sold as matching 2 to 3 trillion. The catch is that the big claim is about the architecture, not a benchmark for GLM 5.4 itself, so there is no score to check yet. Yeah, I would wait for numbers before trusting the headline.

The small test model went from 19 to 30 on math and used up to 15% fewer thinking tokens, which that's a real gain for no new parameters, but it is still a test model. Google proposed this years ago with two of the people behind the original transformer, and Thinking Machines Inkling 2 now loops its middle layer three times, so more labs will probably try it.

GLM 5.4 is live on chat.z.ai now, the API is coming soon, and the weights are promised after some safety work. I would say the loop idea is worth watching, but the GLM claim still needs proof. So yeah, that's that.

**For my projects:**
- homelab-2nd: Route GLM-5.4 through llm-hub (LiteLLM) as a large-model backend for the agents once it ships. Would fit if The API is coming soon and the weights are promised after safety work, so there is nothing to run or route today.

## 12. HARU-4B The Mini Bidirectional Voice Model, by Sam Witteveen
![](https://i.ytimg.com/vi/rOOG2O3GrpE/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=rOOG2O3GrpE · **Karakeep:** `syrwzpa3sdbunp68ji5vk8ke`

**In short:** HARU-4B is an open, Apache 2 licence bidirectional voice model from Higurashi that listens and speaks at the same time. I would say it is a serious base model, not a ready voice assistant.

**Key points:**
- Higurashi's full duplex model is built on Qwen 3.5 4B, with the audio parts pushing the checkpoint closer to 5B.
- It was pretrained on over 40 million hours of audio across more than 160 languages, with nine main languages claimed.
- Audio uses Microsoft's Vibe Voice continuous vectors at about 7.5 frames per second, with a four-layer MLP audio head.
- Apache 2 licence; official builds are PyTorch, an MLX Mac app and a vLLM Omni plugin; PyTorch needs about 12GB GPU.
- The community speech.cpp GGUF build is the popular route; 8-bit is the lowest usable quant and 4-bit breaks punctuation.

**Details:** HARU-4B aims for the Gemini Live style experience in one open model: it listens and talks at the same time, instead of a walkie-talkie STT, LLM and TTS chain. Unfortunately it is a base model, so the demos are rough, and at low classifier-free guidance it falls back to bland assistant lines. The interesting part is the design. It swaps Moshi's discrete audio tokens and depth transformer for continuous Vibe Voice vectors and a small MLP head, and it sits on Qwen 3.5 4B rather than an English-centric backbone. That gives it multilingual audio and reference voices, plus Mac builds through MLX. The catch is that it needs about 12GB of GPU, which is a lot for my cluster, and the community GGUF work says 8-bit is the floor. I would say it is worth watching for a local voice front door, but not something I would drop into a service this month. So yeah, that's that.

**For my projects:**
- homelab-2nd: replace the Speaches and Voicebox chain with one bidirectional HARU-4B voice model served behind llm-hub. Would fit if it is a base model with rough demos, needs about 12GB GPU, and 8-bit is the lowest usable quant.

## 13. 94% Fewer Tokens? I Tested Gortex With Claude Code, by Better Stack
![](https://i.ytimg.com/vi/6qQN_xW_0rc/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=6qQN_xW_0rc · **Karakeep:** `hj3lfiuhufiw8ebydvwd8wbw`

**In short:** Gortex is a free open-source code-graph tool for coding agents, with one published example dropping 11,500 tokens to 688; I would say it looks useful for multi-repo work, but the savings are only an estimate.

**Key points:**
- Free and open source; builds a knowledge graph of functions, dependencies, callers and interfaces across about 257 languages.
- Published example: 11,500 tokens down to 688, a 94% reduction.
- Runs as one native binary with a daemon; setup needs no Docker, virtualenv or database, and it watches files for live updates.
- Supports cross-repo analysis and API contract mismatch checks; Claude Code can query it over MCP.
- Indexing a very large repo can use several gigabytes of memory, and the token dashboard compares against an estimated normal workflow.
- Relatively new project with a couple thousand GitHub stars; reported issues include git worktrees and agent integration, and the agent can ignore it.

**Details:** Gortex builds a knowledge graph of a codebase so an agent can ask about callers, dependencies and change impact instead of grepping and reading whole files. The catch is that the headline number is one published example: 11,500 tokens down to 688, or 94% fewer, and the dashboard's savings are estimates against a guessed normal workflow, not proof. What it does have is a free open-source tool with one native binary, a daemon that watches files and updates only the relevant parts, multi-repo tracking and API contract checks. In the video, setup on a Mac is an installer, `gortex install`, then starting the daemon; no Docker, no virtualenv, no separate database. Claude Code then traces `process_payment`, finds affected code and relevant tests through graph tools, and later checks two repos for mismatched or unmatched endpoints. Under the hood it uses Tree-sitter, with deeper resolution for major languages through language server integration. Graphy and GitNexus overlap; Gortex's angle is the shared daemon and token dashboard. It can still be ignored by the agent, large repos can take several gigabytes of memory, and there are reported issues with git worktrees and agent integration. For a tiny repo it is overkill. So yeah, that's that.

**For my projects:**
- code-factory: add Gortex as a graph query step before the Builder edits and the Reviewer approves, so change impact comes from callers and dependencies instead of file reads. Would fit if only if the stages actually query it, since the agent can ignore it.

**Spark (code-factory):** Osiris could run Gortex over the engine to map module dependencies before the next wasm port

## 14. 5 new open-source apps worth making room for this weekend, by MakeUseOf
![](https://static0.makeuseofimages.com/wordpress/wp-content/uploads/wm/2026/11/macos-desktop-helix-screenbox-ente-netbird-kudu-apps.jpg?w=1600&h=900&fit=crop)
**Source:** https://www.makeuseof.com/best-new-open-source-apps/ · **Karakeep:** `b72bb2lcki6alc09u6vjg0pa`

**In short:** A weekend roundup of five open-source apps: Ente, Helix, NetBird, plus Kudu and Screenbox. Ente and NetBird are the ones with a real job for my homelab, but only if they can be run on k3s.

**Key points:**
- Ente is an open-source, end-to-end encrypted cloud: Ente Photos is an alternative to Google Photos and iCloud Photos with face detection, semantic search, shared albums and family plans, with 10GB free.
- Ente Auth is a free 2FA authenticator and Ente Locker holds up to 100 items free, or 1,000 if you already pay for Ente Photos.
- Helix is a Rust terminal editor that is modal and selects first, with built-in LSP, Tree-sitter, multiple cursors and a fuzzy picker; the writer's Neovim config is about 300 lines of Lua against about 30 lines of TOML.
- Helix's weak spots are no marks and a dot key that only repeats the last insert.
- NetBird is a self-hostable Tailscale alternative on WireGuard, starting with groups and access policies, with the management service, signal server and relays all self-hostable.
- Face detection and search run on your own device, so initial indexing on a big library takes a while.

**Details:** Ente is the interesting one for a homelab: end-to-end encrypted cloud storage with photos, 2FA and a document locker, and face detection runs on the device so initial indexing on a big library takes a while. Helix is a Rust terminal editor with LSP and Tree-sitter out of the box, and the writer's Neovim config is about 300 lines of Lua against about 30 lines of TOML for Helix; the catch is no marks and a weak repeat. NetBird is the self-hostable Tailscale alternative, a WireGuard mesh with groups and access policies from the start, management, signal and relays all self-hostable; Tailscale still wins on polish. The other two are a system cleaner and a video player, named in the comments as Kudu and Screenbox. I would say Ente and NetBird are the only ones with a real job here, and both still need a Kubernetes path before they go in.

**For my projects:**
- homelab-2nd: Ente could sit next to Nextcloud as the photo library that survives, with NetBird as a private WireGuard mesh alongside Cloudflare Tunnel. Would fit if no Kubernetes path yet.

**Projects:**
- [Ente](https://github.com/ente/ente): 💚 End-to-end encrypted cloud for everything. Contribute to ente/ente development by creating an account on GitHub.
- [Helix](https://helix-editor.com/): A post-modern modal text editor.
- [NetBird](https://github.com/netbirdio/netbird): NetBird securely connects people, machines and AI agents across any network with one identity-based Zero Trust platform. Powered by peer-to-peer WireGuard® - netbirdio/netbird.
- [Kudu](https://usekudu.com/): 25+ tools to clean, optimize, and protect your Windows, macOS, and Linux machines. Open source, no ads, no bloatware.
- [Screenbox](https://github.com/huynhsontung/Screenbox): LibVLC-based media player for the Universal Windows Platform - huynhsontung/Screenbox.

## 15. rustel - live-code music in your terminal - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2023/04/musical-notes-2128-03.jpg)
**Project:** [rustel](https://github.com/tzfm/rustel)
**Source:** https://www.linuxlinks.com/rustel-live-code-music-terminal/ · **Karakeep:** `s3f9ussfjfdhnds5zzdhyaue`

**In short:** rustel is a terminal live-coding environment for Strudel patterns, with an integrated editor, mixer and visual feedback. I would say it's a good fit for people who compose by typing, but it does not land in any of my projects.

**Key points:**
- Native terminal app for Strudel musical patterns, with synthesis, samples and effects.
- Integrated editor, mixer, oscilloscope, piano roll and spectrum views.
- Live updates without stopping playback; a broken edit keeps the last working pattern.
- External editor workflow with file monitoring and automatic reload.
- VST3, Csound, MIDI, OSC, Ableton Link, plus offline WAV and MP3 rendering.
- Free and open source under GNU Affero General Public License v3.0.

**Details:** So it brings the Strudel pattern language out of the browser and into a native terminal app, with an editor, mixer and visual feedback built in. Patterns can be edited inside it or in an external editor, and rustel watches the file and reloads on save. If an edit breaks, the last working pattern keeps playing, which is a sensible safety net. It also speaks to VST3, Csound, MIDI, OSC and Ableton Link, and can render offline to WAV or MP3. That is a lot of surface area for a terminal program, and the page presents it as electronic composition software rather than a simple toy. I would say it does quite a good job for live coding, but it is still a specialist tool. It runs on Linux, macOS and Windows, so at least the platform is not the blocker.

**For my projects:** Nothing for my projects, terminal live-coding of Strudel patterns is not a job any of my projects has, so there is nothing for it to replace or sit next to.

**Spark (riffradar):** Rustel could render Strudel patterns to WAV and DeChord could recognise the chords to seed new Riff Radar guessing rounds.

## 16. Attention Required! | Cloudflare, by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Project:** [tracker.debian.org](https://tracker.debian.org/pkg/gamescope)
**Source:** https://9to5linux.com/debian-14-forky-now-runs-on-the-steam-deck-with-most-hardware-working · **Karakeep:** `k206wb2ymscurnrrglgejm9o`

**In short:** Debian 14 'Forky' now runs on the Steam Deck with most hardware working, and I would call it a good start with a few rough edges left.

**Key points:**
- Debian's Gaming Hardware Team, with maintainer Aryan Karamtoth, got Forky running on the Steam Deck.
- They used a live KDE Plasma ISO and the Calamares installer, because the standard installer gave a glitchy pixelated screen.
- The standard kernel boots fine, drive detection works, and sleep, suspend and hibernation all function.
- The AMD RDNA 2 GPU has both OpenGL and Vulkan support, and Wayland, Gamescope, display rotation and external screen switching work.
- Inputs and Wi-Fi work out of the box, but connecting a Steam Controller at the same time can stop the built-in touchpads until a reboot.
- Audio and power management are untested, Secure Boot is unknown, and four tested games ran without issues.

**Details:** Debian 14 'Forky' was picked over stable for its newer kernel, and the team used a live KDE Plasma ISO since Valve already ships Plasma on SteamOS. The standard kernel boots fine, drive detection works, and sleep, suspend and hibernation all function. Graphics are covered too: the Steam Deck's AMD RDNA 2 GPU has both OpenGL and Vulkan backends. Wayland, Gamescope, display rotation through randr and switching to an external screen all behave. Inputs are all functional, including the analog sticks, both touchpads, touchscreen and gyroscope, and Wi-Fi works out of the box. The SDDM login screen starts in portrait and fixes itself after login. The Steam Controller works, though connecting it at the same time as the deck can make the built-in touchpads stop responding until a reboot. They tested Deep Rock Galactic, Aperture Desk Job, Dave the Diver and DOOM 2016, all without issues. Audio and power management are still untested and Secure Boot status is unknown, so I would call it a good start rather than a finished thing. A comment also notes Gamescope is back in the Debian repos. So yeah, that's that.

**For my projects:** Nothing for my projects, a Debian Steam Deck operating system is not something my projects run, and none of them needs a gaming or desktop OS.

**Spark (homelab-2nd):** Osiris Web could be played on a Steam Deck running Debian Forky as a handheld Pharaoh machine

## 17. Wallos - self-hosted subscription tracker - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/09/finance-1202.jpg)
**Project:** [Wallos](https://github.com/ellite/Wallos)
**Source:** https://www.linuxlinks.com/wallos-self-hosted-subscription-tracker/ · **Karakeep:** `uhed9tby1webwreoykk6800q`

**In short:** Wallos is a self-hosted PHP subscription tracker with calendars, reminders and multi-currency support. I would say it is a useful finance utility, but it does not land in any of my projects.

**Key points:**
- Self-hosted subscription manager with dashboard, calendar and statistics views.
- Tracks renewals, amounts, intervals, categories, folders and multiple currencies.
- Sends reminders via email, Discord, Pushover, Telegram, Gotify, ntfy and webhooks.
- Supports multiple household members, custom logos, themes and OpenID Connect.
- Optional AI spending recommendations via ChatGPT, Gemini, OpenRouter, Ollama or OpenAI-compatible services.
- GPL v3, written in PHP, by Miguel Ribeiro.

**Details:** Wallos gives one web place for recurring payments, upcoming renewals and spending breakdowns, with a mobile-friendly interface and support for multiple currencies. It can send reminders through several channels, manage subscriptions for more than one household member and generate optional AI recommendations on a weekly or monthly schedule. It is free and open source, but I do not run a finance or subscription tracking service in my projects, and it does not close one of the gaps I have listed. It could sit next to the other web apps in k3s, yet that is not a gap I am trying to close.

**For my projects:** Nothing for my projects, a self-hosted subscription tracker for recurring payments, and none of my projects tracks subscriptions or closes a listed gap.

## 18. How Netflix Cut Crashes To Almost Zero (Temporal), by Better Stack
![](https://i.ytimg.com/vi/FwcvrWEldKI/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=FwcvrWEldKI · **Karakeep:** `uh926oshoo02vc7lxrnnt5n9`

**In short:** Temporal is an open-source durable workflow engine from the Uber lineage. I would say it is clever and heavy: crash-proof multi-step runs, but four services and a database before you get anything.

**Key points:**
- Open source, MIT-licensed server written in Go; the dev server is one binary, while production needs four services backed by Postgres, MySQL or Cassandra.
- Workflows are plain functions run top to bottom; activities wrap outside calls; workers on your own machines poll the server and report back.
- Crash recovery uses replay from an event history, so finished steps return saved results instead of running twice.
- Retries are built in, starting at one second and doubling to 100 seconds, with no default retry limit.
- Netflix cut deployments failing from a temporary glitch from 4% to 0.0001%; OpenAI calls Temporal critical for codec.
- A workflow stops once its history reaches about 51,000 entries, so long runs need a handover to a fresh workflow.

**Details:** Temporal came out of Uber, where engineers were spending 80% of their time on retry and recovery code. It is an open source platform for durable execution: you write a workflow as one function, pull outside calls into activities, and run workers on your own machines while the server keeps the event history. The server never runs your code.

When a worker dies, another one replays the function from the top and returns saved results for finished steps until it reaches the first unfinished one. Retries are exponential from one second to 100 seconds and have no default cap. Sleeps can last years, and workers use nothing while waiting. There is a catch: a workflow stops once its history hits roughly 51,000 entries, so a long job has to save state and hand off to a fresh workflow.

The dev server is one binary, but production means four services plus a database, and that is a lot to babysit for a single pipeline. OpenAI calling it critical for codec is a nice badge, and it tells you more about who buys this than about whether I need it. For my own use, the idea of a crash-proof multi-step run is attractive, but only if it can live in k3s without becoming another pet service. So yeah, clever, but heavy.

**For my projects:**
- morning-brew: Run the fetch, transcript, writer, lint and publish steps as one Temporal workflow with retries, so a crash mid-run resumes from the last finished step instead of restarting the whole day. Would fit if It adds four services plus a database and the source mentions no Kubernetes path or metrics story.

## 19. 12 Best Free and Open Source CLI Command Schedulers - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2021/11/command-schedulers.png)
**Source:** https://www.linuxlinks.com/best-free-open-source-cli-command-schedulers/ · **Karakeep:** `fhjvd3j7sn7cichogupltmhb`

**In short:** LinuxLinks rounds up fourteen named CLI schedulers around cron; I would say most are just cron with a hat on, and only Dkron and Dagu look like they do more than run a command on a timer.

**Key points:**
- The roundup names cron, Vixie cron, cronie, fcron, systemd, Supercronic, Ofelia, Dkron, mcron, Dagu, anacron, snooze, Chadburn and runcron.
- cron is for repetitive tasks, at is for one-off tasks, and crontab creates the file cron reads.
- Only free and open source software is eligible for inclusion.
- Several tools target machines that are not always on or container setups: fcron, anacron, Supercronic, Ofelia, Chadburn and runcron.
- Dkron is the distributed cloud-native option and Dagu is described as a lightweight workflow orchestration engine.

**Details:** LinuxLinks has rounded up free and open source CLI schedulers, with cron as the baseline and at for one-off jobs. Most of the list is familiar territory: cronie is the modern cron, mcron replaces Vixie cron, anacron and fcron cover machines that are not always on, and snooze is a small timer utility. The container crowd gets Supercronic, Ofelia, Chadburn and runcron, while systemd is there as the suite that already runs half the machine. The two that stand out to me are Dkron, because it is distributed and aimed at cloud-native setups, and Dagu, because it is a workflow engine rather than a single command runner. I would say it is a useful map of the options, but I do not see a gap in my own setup that these close. Kubernetes already has CronJobs, and nothing here promises monitoring or proof that a job actually ran.

**For my projects:** Nothing for my projects, Command scheduling is already covered by Kubernetes CronJobs, and none of these schedulers adds monitoring or proof that a job ran.

**Projects:**
- [cron](https://github.com/cronie-crond/cronie)
- [cronie](https://github.com/cronie-crond/cronie)
- [fcron](https://anacron.sourceforge.net/)
- [systemd](https://github.com/systemd/systemd): The systemd System and Service Manager . Contribute to systemd/systemd development by creating an account on GitHub.
- [Supercronic](https://github.com/aptible/supercronic): Cron for containers. Contribute to aptible/supercronic development by creating an account on GitHub.
- [Ofelia](https://github.com/mcuadros/ofelia): A docker job scheduler (aka. crontab for docker). Contribute to mcuadros/ofelia development by creating an account on GitHub.
- [Dkron](https://github.com/dkron-io/dkron): Dkron - Distributed, fault tolerant job scheduling system https://dkron.io - dkron-io/dkron.
- [mcron](https://www.gnu.org/software/mcron/): Mcron - GNU Project - Free Software Foundation.
- [Dagu](https://github.com/dagucloud/dagu): Self-hostable workflow orchestrator for teams whose main work isn&amp;#39;t orchestration. Declarative YAML over your scripts, SSH commands, containers, etc; keep workflows separate from business l….
- [anacron](https://anacron.sourceforge.net/)
- [snooze](https://github.com/leahneukirchen/snooze): Run a command at a particular time. Contribute to leahneukirchen/snooze development by creating an account on GitHub.
- [Chadburn](https://github.com/PremoWeb/chadburn): Chadburn is a scheduler alternative to cron, built on Go and designed for Docker environments. - PremoWeb/chadburn.
- [runcron](https://github.com/msantos/runcron): Simple, safe, container-friendly cron alternative. Contribute to msantos/runcron development by creating an account on GitHub.

## 20. Frame generation on NVIDIA cards: DLSS on RTX 40/50, FSR 3 elsewhere, by Open-source Projects
![](https://opengraph.githubassets.com/1/trustno1-coder/victory-nvidia)
**Project:** [victory-nvidia](https://github.com/trustno1-coder/victory-nvidia), also [VIctory-NVIDIA](https://github.com/trustno1-coder/VIctory-NVIDIA)
**Source:** https://www.opensourceprojects.dev/post/victory-nvidia · **Karakeep:** `w8vdmj9rsxaiqro9tcnyz8be`

**In short:** A Windows launcher for one Xbox Series game build that picks DLSS or FSR 3 frame generation by GPU; I would say it is clever for that narrow case and useless to me.

**Key points:**
- Windows executable that sits next to game_scarlett_master.exe in a dump of the title's Xbox Series build v1.0.2.1.
- RTX 40 and 50 get DLSS frame generation at 2x and up to 6x; RTX 20 and 30 get FSR 3 at 2x with DLSS upscaling still on.
- Cards without DLSS get FSR 3 at 2x but are limited to the Series S profile.
- FSR 3 needs about 30 MB from AMD's GitHub and DLSS about 70 MB from NVIDIA's, each checked against a tested copy and vendor signature.
- On Windows 10 it can fetch a roughly 22 MB D3D12 runtime from nuget.org for shader model 6.6.
- Settings, saves, caches and logs go under %LOCALAPPDATA%\victory, except the D3D12 folder.

**Details:** It is not a general frame generation tool. It is a launcher for one console build, and it decides the path from the GPU: DLSS on RTX 40 and 50, FSR 3 on RTX 20 and 30, FSR 3 at 2x for other cards. The README is honest that non-DLSS Series S runs were not tested. The download handling is the part I liked reading about: vendor files come from AMD and NVIDIA, with signature checks, and Windows 10 gets a Microsoft D3D12 runtime for shader model 6.6. For me there is no project line for a game dump, so it stays a curiosity. So yeah, that's that.

**For my projects:** Nothing for my projects, No project runs a game dump or a frame-generation launcher, so it has no home here.

## 21. 386 front-end review rules your AI agent can actually use, by Open-source Projects
![](https://opengraph.githubassets.com/1/thedaviddias/front-end-checklist)
**Project:** [mcp.frontendchecklist.io](https://mcp.frontendchecklist.io), also [Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist)
**Source:** https://www.opensourceprojects.dev/post/front-end-checklist · **Karakeep:** `isau5al57rz0gw4p9weljspx`

**In short:** Front-End Checklist packages 386 front-end review rules into a browsable site and a hosted MCP server, and I would say it is a useful review rubric for agent-driven front-end work rather than a new pipeline on its own.

**Key points:**
- 386 English rules across 11 categories: HTML, CSS, JavaScript, accessibility, performance, SEO, security, images, privacy, i18n and testing.
- Each rule has an explanation, remediation guidance and verification steps, and rules are tagged Critical, High, Medium or Low.
- The hosted MCP server at mcp.frontendchecklist.io exposes 11 tools for querying rules, running audits and walking through remediation.
- Rules can also be browsed at frontendchecklist.io or worked through in the README.
- Local setup uses pnpm: pnpm install, pnpm dev, pnpm validate:rule-structure, pnpm score:rules, pnpm generate:skills and pnpm generate:readme.
- The repository is github.com/thedaviddias/front-end-checklist.

**Details:** The MCP part is the bit that matters to me. An agent can query the rule corpus and run a structured audit instead of me pasting a checklist into a prompt, and the priority tags help triage 386 items without turning it into a wall of text. The rule pages also include verification steps and AI prompts, which fits agent-assisted review rather than manual ticking. It is honest about scope too: it reviews implementation quality, not whether you should use a modal or a drawer. The downside is that it is still a generic front-end rubric, so it will not know my repo's own checks and will not fix anything by itself. So I would use it as input to a review stage, not as a gate on its own. For a front-end diff it gives the reviewer a concrete list of things to look for, and that is worth having. For non-front-end work it is just noise.

**For my projects:**
- code-factory: Feed the hosted MCP rule corpus into the Reviewer stage as structured audit input for front-end diffs. Would fit if It is a generic rubric that does not know the repo's own checks, so it can inform review but not gate it.

## 22. A full-featured online IDE for web development in your browser, by Open-source Projects
![](https://opengraph.githubassets.com/1/codesandbox/codesandbox-client)
**Project:** [codesandbox-client](https://github.com/codesandbox/codesandbox-client)
**Source:** https://www.opensourceprojects.dev/post/codesandbox-client · **Karakeep:** `h0zi7tx5xpa7qg7r93q93bmc`

**In short:** CodeSandbox client is the open-source browser front end for the CodeSandbox IDE, with the API server and extractor kept separate and only partly open. I would say it is more useful as a reference for how a browser IDE is built than as something I would deploy.

**Key points:**
- It is the client web application for CodeSandbox, not the whole product; the Phoenix API server, Nginx config and Git Extractor are separate.
- The client is maintained with Lerna, so expect a monorepo with multiple packages.
- A CLI can upload a CodeSandbox project from the command line.
- The README lists 153 contributors and badges for PRs welcome and first-timers-only.
- Cross-browser testing uses BrowserStack and CircleCI.
- The README is thin on setup instructions; the official docs at codesandbox.io/docs/learn/introduction/overview are the source of truth.

**Details:** The article presents codesandbox-client as the part you actually see when using CodeSandbox in a browser. It is upfront that the client is only one piece: the API server, Nginx config and Git Extractor live elsewhere, and only some of those pieces are open source. That honesty is useful, because it tells you exactly what cloning this repo gives you. The Git Extractor pulls source out of GitHub repositories, and the CLI lets you upload a project from the terminal rather than only through the browser. The contributor story looks welcoming, with 153 contributors and badges aimed at first-time contributors, and the browser testing badges point to the right concern for a tool whose premise is running in a browser. The main caveat is setup: the README explains what the project is and where the docs live, but does not walk through a local build. I would treat this as reading material and a possible contribution target, not as a drop-in service for my own stack.

**For my projects:** Nothing for my projects, a browser IDE for web development; none of my projects runs or needs one, and this repo ships only the client half anyway.

## 23. Self-hosted YouTube client that falls back to SABR when side doors close, by Open-source Projects
![](https://opengraph.githubassets.com/1/biolend83/tubehaus)
**Project:** [tubehaus](https://github.com/biolend83/tubehaus)
**Source:** https://www.opensourceprojects.dev/post/tubehaus · **Karakeep:** `gl4x8kjehh40vtp502lm3qtp`

**In short:** TubeHaus is a self-hosted YouTube client with an app and a Docker server that falls back to SABR when the usual extraction breaks; I would say it's clever, but it has no home in my projects.

**Key points:**
- Two flavours: a standalone app for Android, Android TV, Google TV, Windows, macOS, Linux and iPad/iPhone, plus a Docker server you watch in a browser.
- The server keeps YouTube off your devices and routes YouTube traffic through Cloudflare WARP.
- Falls back to SABR, the protocol youtube.com streams with, using its own BotGuard token and no account.
- Subscriptions, history and playlists live on the device or server and export to any format.
- AGPL-3.0, with amd64 and arm64 images, so a Raspberry Pi is fair game.
- Not affiliated with YouTube or Google; scraping-adjacent tools carry breakage and attention risk.

**Details:** TubeHaus is an open-source self-hosted YouTube client built around the idea that side doors keep closing. The server version runs on any Docker host, talks to YouTube through Cloudflare WARP, and lets every device in the house share one library or keep separate ones. The app is the lower-effort route for one device, and it is the only place with offline downloads, background play, picture-in-picture and the mpv player on desktop. The SABR fallback gives it a second leg when normal extraction gets patched, but it is still cat-and-mouse work. I would say it is a thoughtful take, but I have no YouTube client line in my homelab to replace.

**For my projects:** Nothing for my projects, no YouTube client line in my homelab to replace.

**Spark (riffradar):** DeChord could recognise chords in a practice video fetched by TubeHaus and RiffRadar could log the key and progression

## 24. A hierarchical note-taking app for building large personal knowledge bases, by Open-source Projects
![](https://opengraph.githubassets.com/1/triliumnext/trilium)
**Project:** [Trilium](https://github.com/TriliumNext/Trilium)
**Source:** https://www.opensourceprojects.dev/post/trilium · **Karakeep:** `p2g8xfihrd8mbxrpy2y82n92`

**In short:** Trilium Notes is a free, open-source, cross-platform app from TriliumNext for building large hierarchical personal knowledge bases, and I would say the cloning feature is the part that earns its keep.

**Key points:**
- Free and open source, cross-platform note app maintained under the TriliumNext organisation.
- Notes live in an arbitrarily deep tree, and a single note can be cloned into multiple places.
- Editor covers WYSIWYG with tables, images and math, markdown autoformatting, and code notes with syntax highlighting.
- Navigation includes full text search, quick movement between notes, and hoisting into a subtree.
- Note revisions are versioned seamlessly, and attributes attach metadata to notes.
- Stable release recommended, with a nightly build updated daily; Docker setup available for running it as a server.

**Details:** So Trilium Notes from TriliumNext is a free, open-source, cross-platform note app built for large hierarchical personal knowledge bases. Notes live in an arbitrarily deep tree, and the wrinkle is cloning: one note can appear in several places in the tree at once, so you do not have to duplicate it or pick one home. There is a WYSIWYG editor with tables, images and math, markdown autoformatting, and a code note mode with syntax highlighting, plus full text search, hoisting to zoom into a subtree, seamless versioning and attributes for metadata. I would say the cloning is the part that earns its keep, because forcing one parent per note is where most hierarchical tools start to hurt. It is built for depth, and if you just want a scratchpad, that is more structure than you need. The docs are taken seriously too, with a full site, in-app help via F1, and a README translated into more than twenty languages.

**For my projects:**
- homelab-2nd: sit next to docs-mcp as a hierarchical note store for agent manuals and personal notes. Would fit if no Kubernetes path mentioned, only a Docker setup.

**Spark (riffradar):** DeChord could drop recognised chord progressions into a Trilium note tree and RiffRadar could clone the same progression under each song that uses it

## 25. Desktop apps in Go with native UI or web frontend, by Open-source Projects
![](https://opengraph.githubassets.com/1/egoist/mygo)
**Project:** [mygo](https://github.com/egoist/mygo)
**Source:** https://www.opensourceprojects.dev/post/mygo · **Karakeep:** `frkv6jn8iijcemeru76ph86o`

**In short:** MyGo is a Go framework for desktop apps with native or web UI. I would say it is not worth it for my projects because nothing I run needs a desktop front end.

**Key points:**
- Pure Go, no cgo, builds for macOS, Linux and Windows from any machine, with cross-compilation as the default.
- Each window can use the OS webview (WKWebView, WebKitGTK, WebView2) or a native GPU-drawn UI written in Go.
- Web-fronted windows get a TypeScript client generated from Go services, with typed IPC, streaming and events.
- Native UI includes flexbox and grid, widgets, virtualised lists, SVG icons, animations and screen reader support.
- Shipping covers app bundles, DMGs, Windows installers, Debian and RPM packages, PKGBUILDs, signing, notarisation and signed delta updates.
- Needs Go 1.27.3 or newer; web apps also want Bun or npm.

**Details:** MyGo comes from egoist and aims at Go developers who want desktop and mobile reach without cgo or a bundled runtime. It mixes webview windows with a native Go UI toolkit, and the README examples are short: bind a Greeter service and call it from generated TypeScript, or draw a column, text and button from state. The native side has layout, text editing, virtualised lists and accessibility, while the desktop API covers tray, menus, shortcuts, notifications and file associations. Shipping is unusually complete, down to signed auto-updates. I read about this, I did not run it, so I am judging the shape rather than the feel. The catch for me is scope: it is a broad framework, and a project this wide earns trust through real apps shipped on it. My homelab is server apps behind Cloudflare Tunnels, and my factory work goes through Paperclip, so a desktop UI framework has no slot to fill. It might still be a good weekend poke if you want a small Go desktop tool.

**For my projects:** Nothing for my projects, It is a desktop UI framework, and nothing I run needs a desktop front end.

## 26. Intel One Mono: a monospaced font designed with low-vision developers, by Open-source Projects
![](https://opengraph.githubassets.com/1/intel/intel-one-mono)
**Project:** [intel-one-mono](https://github.com/intel/intel-one-mono)
**Source:** https://www.opensourceprojects.dev/post/intel-one-mono · **Karakeep:** `edjqjrfhz835okr6w471agpt`

**In short:** Intel One Mono is an open-source monospaced font with four weights and italics, built with feedback from low-vision developers. I would say it is worth a try if your current coding font leaves you squinting, though it is still just a font.

**Key points:**
- Made by Frere-Jones Type with the Intel Brand Team and VMLY&R, released under an open-source font licence.
- Four weights, Light, Regular, Medium and Bold, each with matching italics, covering over 200 Latin-script languages.
- Ships as .otf and .ttf for desktop, .ttf for mobile apps, and .woff and .woff2 for web.
- Programming ligatures sit behind stylistic set ss01, with ss02 turning <= and >= into arrow forms and ss03 adding a www ligature.
- Release 1.5 adds an alternate number three with round-top, numerator, denominator, superior and inferior variants via ss04.
- The README recommends 7 points and larger in print and 9 pixels and larger on screen.

**Details:** The font was designed for clarity and legibility, with a panel of low-vision and legally blind developers giving feedback at every stage. The .ttf, .woff and .woff2 files were manually optimised for screen display, with improved clarity on Windows called out. Small details include a colon raised in operators, contextual raising between numbers through ss11 or globally through ss12 or salt, plus superscript and subscript figures and numerator and denominator support.

I would say the useful part is the combination of low-vision-informed design, manual screen optimisation and programmer-focused OpenType features. If you are happy with your current setup, you probably do not need to switch. For me it is an editor preference rather than a service I run, so there is no project fit.

**For my projects:** Nothing for my projects, It is a coding font and editor preference, not a service I run in any project.

## 27. Unstructured - document parsing and preprocessing library - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2019/10/nlp-natural-language-processing-cognitive-computing-technology-concept.jpg)
**Project:** [unstructured](https://github.com/Unstructured-IO/unstructured)
**Source:** https://www.linuxlinks.com/unstructured-document-parsing-preprocessing-library/ · **Karakeep:** `m9qbz9nc3y105552kx33rjzs`

**In short:** Unstructured is a Python library from Unstructured and contributors that parses PDFs, Word, slides, spreadsheets, HTML, email and images into structured elements, and I would say it is worth a look for feeding a doc index, but only if I am willing to wire it in myself.

**Key points:**
- Apache License 2.0, written in Python, developer Unstructured and contributors.
- Extracts from PDFs, Word, PowerPoint, spreadsheets, HTML, plain text, Markdown, XML, JSON, email and image-based documents.
- Partitions content into titles, narrative text, list items and tables, with metadata preserved.
- Includes OCR for scanned documents and images, layout analysis, cleaning and chunking, including title-aware chunking.
- Automatic file type detection and configurable processing functions for different formats.
- Free and open source, with integration facilities for ingestion and preprocessing workflows.

**Details:** Unstructured is a document parsing and preprocessing library, written in Python and released under the Apache License 2.0 by Unstructured and contributors. It turns PDFs, Word documents, PowerPoint files, spreadsheets, HTML, plain text, Markdown, XML, JSON, email and image-based documents into structured elements instead of one text blob, so headings, paragraphs, lists and tables survive the trip. It also does automatic file type detection, OCR for scans, layout analysis, cleaning and chunking, including title-aware chunking and table handling, and so it is more than a plain text extractor.

What is still missing is a running service or a Kubernetes path, because this is a library, so someone still has to build the ingestion around it. What is done is the parser itself, and it looks like quite a good job for a docs index. It has OCR and chunking, which that's two big things, and both are parts I would otherwise have to build. So yeah, that's that.

**For my projects:**
- homelab-2nd: sit next to docs-mcp and replace its ingestion step with Unstructured parsing and chunking for manuals. Would fit if no running service or Kubernetes path; someone still has to build the ingestion around it.

## 28. you need to try Nod RIGHT NOW!! (n8n’s open-source AI agent), by NetworkChuck
![](https://i.ytimg.com/vi/_rUMZwo_bY0/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=_rUMZwo_bY0 · **Karakeep:** `swsbiqma0s8rocijb1ezcxy3`

**In short:** Nod is n8n's open-source AI agent with its own computer, a password vault and a checker between the agent and risky actions. I would say the security split is the interesting part, but it is still a research preview, so I would not hand it real credentials yet.

**Key points:**
- Open-source agent from n8n; built on Pi and can use any model, including local ones.
- Hostinger KVM4 VPS was 70% off, with an extra 10% via code network chuck.
- Agent runs in its own container; browser work happens in a separate Vercel Labs agent-browser container.
- Vault stores passwords and cards; the server fills them without the agent seeing them.
- Sending email or other actions must pass a separate checker agent; memory writes also go through a separate memory agent.
- Research preview: one continuous chat, scheduling, app and MCP connections, Telegram, WhatsApp and a desktop app.

**Details:** Nod is n8n's take on the open-source personal agent, the sort of thing people compare with Dot, Rockbot and Duet. The pitch is control: you pick the model, including a local one, and the agent gets its own container on your machine or VPS. The part that caught my eye is the security split. Risky work like logging in or sending email is not done by the model directly. The browser runs in a separate container, and when a password is needed the server fills it in without the agent seeing it. There is also a checker that has to confirm the user asked for the action, plus a separate memory agent that verifies a memory before writing it. That is a lot of machinery, but it is the right instinct for an agent with credentials.

The tour in the video is Hostinger-heavy: KVM4 at 70% off, an extra 10% with network chuck, Composio for email, one continuous chat, scheduling, app and MCP connections, Telegram and WhatsApp, a desktop app from GitHub, and a vault for passwords and cards. There is automatic preparation, usage tracking, and memory you can trace back to the exact moment. The catch is that it is a research preview, and the demo is on a sponsored VPS rather than a quiet home box. Initial feedback is that it is clever and a bit wonky, and I would not trust it with real passwords until the restore and audit story is clearer.

**For my projects:**
- agent-fleet: sit next to the Hermes gateway profiles as an agent colleague with its own container and checker gate. Would fit if it is still a research preview without a clear restore or audit story.

**Spark (agent-fleet):** honcho could add a separate memory verifier agent that confirms a memory before writing it, like Nod's memory agent

## 29. Veldmuis Linux - Arch-based KDE Plasma distribution - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/04/Linux-Distributions.png)
**Project:** [veldmuislinux.org/veldmuislinux.org](https://veldmuislinux.org)
**Source:** https://www.linuxlinks.com/veldmuis-linux-arch-based-kde-plasma-distribution/ · **Karakeep:** `qh56uk5q9z3pvka1wexi164l`

**In short:** Veldmuis Linux is an Arch-based KDE Plasma distro with a sunset-veld colour scheme and a small, transparently built image. I would say it is not worth it for my projects, since none of them needs a desktop OS.

**Key points:**
- Arch-based rolling release using pacman, with KDE Plasma and a Calamares installer.
- Developer Ruanne Bornman; originates from South Africa.
- Needs UEFI, an internet connection, at least 8GB of RAM, 12GB of storage, and Secure Boot disabled.
- Repositories, release manifests and installation images are cryptographically signed.
- Ships Firefox, Dolphin, Kate, Okular, Gwenview, Spectacle, Filelight, PipeWire, WirePlumber, mpv and Strawberry.
- Uses systemd-boot, fish as the default shell, and its own Muis terminal alongside Konsole.

**Details:** Veldmuis Linux is a desktop distribution built on Arch, with KDE Plasma and a colour scheme drawn from the African veld at sunset. It aims for an uncluttered desktop rather than a large pile of preinstalled applications. The project leans on transparency: its public repository holds package definitions, installer configuration, image build scripts and release automation, and the repositories, manifests and images are cryptographically signed. Installation needs UEFI, an internet connection, at least 8GB of RAM and 12GB of free storage, with Secure Boot turned off. It is a rolling release through pacman, with systemd-boot updating boot entries after kernel upgrades. Optional application groups cover gaming, development, file synchronisation and downloads, and it supports open source graphics drivers plus optional proprietary NVIDIA drivers via DKMS. The multimedia side uses PipeWire, WirePlumber, mpv and Strawberry, and the default shell is fish. I read about it rather than running it, and my verdict is that it looks coherent but it is not a tool I have a slot for. It is desktop software, not something that would replace or extend a service in my cluster.

**For my projects:** Nothing for my projects, desktop operating system; none of my projects runs a desktop OS, so it has no service to replace or extend.
