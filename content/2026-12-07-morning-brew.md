---
date: 2026-12-07
slug: 2026-12-07-morning-brew
tags: Astronomy, Dwarf Planets, AI Research, Claude, Rubin Observatory, Open Source Software, C Compiler, Embeddable Compiler, Dynamic Code Generation, TinyCC, Linux, BitTorrent Clients, Peer To Peer, BitTorrent
---

Morning Brew for 2026-12-07: 11 items written from 11 hoarded bookmarks and feeds, 0 dropped after a failed retry.

### RSS

## 1. Claude Just Helped Find a Possible Dwarf Planet #claude #astronomy #ai, by Better Stack
![](https://i.ytimg.com/vi/uL3MtxMhZDE/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/uL3MtxMhZDE · **Karakeep:** `zopkzxvkyil54ijmrgv227ug`

**In short:** Claude helped two engineers and an AI researcher spot a possible dwarf planet in Rubin Observatory data. It is a neat astronomy story, not a tool I would run.

**Key points:**
- Two software engineers and an AI researcher found the candidate, and a Rubin Observatory astronomer's own check came back as probably real.
- Claude searched a crowded strip along the Milky Way where Rubin's own software had not, using Rubin's 2025 data.
- Fable 5.2 found a bug in the orbit code; after the fix, 50 billion orbits were tested against old public images and exactly one matched.
- The object appears in 13 archive photos from 2013 to 2019 across two telescopes, and one orbit fits all positions across 12 years.
- The Minor Planet Center designated it 2017 HT119 on December 1st; based on brightness it is roughly the 50th largest known thing in the solar system.
- A Harvard astronomer thinks Claude likely leaned on his team's open source tools, and his team found a different candidate in the same patch without AI two weeks earlier.

**Details:** The team wanted to search where Rubin's own software had not, so Claude went through the research and found the spot in a strip along the Milky Way that is so packed with stars that a faint moving dot just gets lost. The trouble is that a few sightings of a dot is not proof, so they took every orbit that fit those sightings, worked out where each one put the object years earlier, and looked in old telescope photos for something sitting there. For a week they found nothing, which made it look suspicious, but Fable 5.2 found a bug in that orbit code. When they fixed it, they tested 50 billion orbits against old public images and exactly one hit. The object was in 13 archive photos from 2013 to 2019 across two different telescopes, and the 2025 sightings and one orbit fit every position across 12 years. On December 1st the Minor Planet Center gave it the official designation 2017 HT119. Based on its brightness it is roughly the 50th largest known thing in our solar system, counting the sun, planets and moons, and a dwarf planet has to be big enough for its own gravity to pull it around, so this one is just borderline. Nobody has actually measured its size or shape yet. Before anyone says Claude found a planet on its own, a Harvard astronomer who works on Rubin thinks Claude probably leaned on open source tools that he and his team built, and his team announced a different dwarf planet candidate in the same crowded patch about two weeks earlier without using AI. Half a dozen amateurs contacted him in a single week with possible finds that AI had pulled out of Rubin's data.

**For my projects:** Nothing for my projects, astronomy data mining is not a job any of my projects or services does, and there is no Rubin Observatory dataset or research pipeline to plug it into.

## 2. TinyCC - lightweight C compiler - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/05/7060468-devops.jpg)
**Project:** [tinycc](https://github.com/TinyCC/tinycc)
**Source:** https://www.linuxlinks.com/tinycc-lightweight-c-compiler/ · **Karakeep:** `v92jhgzp3p7chblnmjwn0sfy`

**In short:** TinyCC is Fabrice Bellard's tiny C compiler that trades heavy optimisation for speed and can run C like a script; I would say it is quite good for quick compiles but not worth it as a replacement for a real toolchain.

**Key points:**
- Tiny C Compiler, also called TCC, combines compilation, assembly and linking in one tool.
- Direct execution mode compiles and runs C source in a single operation, with command-line arguments.
- libtcc lets other programs embed compilation, including dynamic code generation in memory.
- Optional memory and bounds checking helps catch invalid memory accesses.
- Free and open source under GNU LGPL v2.1, runs on Linux and Windows, by Fabrice Bellard and contributors.

**Details:** I read that it is built for fast compilation and a small footprint, not deep optimisation, so I would treat it as a scripting compiler rather than a production toolchain. The direct run mode is the interesting bit: you point it at a C file and it just runs. libtcc is the other bit, since it lets a program compile C on the fly. I would say it is stable enough to play with, but it does not replace a proper compiler for optimised builds.

**For my projects:**
- code-factory: drop TinyCC into the Builder stage as a fast compile-and-run check for small C snippets before the repo's own check runs. Would fit if it is only a compiler, not a sandbox or merge gate, so it only helps if I wire it into the Builder stage myself.

**Spark (code-factory):** a tiny C sandbox service that compiles and runs untrusted snippets with TinyCC and feeds the result back to the Verifier stage

## 3. 15 Best Free and Open Source Graphical BitTorrent Clients - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2026/01/076-torrent.png)
**Source:** https://www.linuxlinks.com/best-free-open-source-graphical-bittorrent-clients/ · **Karakeep:** `rnbzy3ej8vdgjkbi7y7hkcqe`

**In short:** A roundup of 15 free and open source graphical BitTorrent clients for Linux, and qBittorrent is already the one running in my arr-stack, so this is mostly a shopping list I do not need.

**Key points:**
- 15 clients listed: qBittorrent, Gopeed, Motrix, BiglyBT, Tribler, Transmission, KTorrent, Fragments, Varia, TrguiNG, Deluge, PikaTorrent, Tremotesf, Planetary, Gabut Download Manager
- Only free and open source software eligible for inclusion
- BitTorrent is a distributed P2P protocol; transmission rates are faster than HTTP/FTP because pieces download from multiple peers at once
- Legitimate uses include public domain and Creative Commons content
- Tribler includes its own Tor-like onion routing network
- TrguiNG, Tremotesf and Planetary are remote interfaces for Transmission rather than full clients

**Details:** LinuxLinks rounded up fifteen graphical BitTorrent clients, all free and open source. qBittorrent is the one I already run through the arr-stack, and it is a solid, boring, stable client with a web UI that hooks into Sonarr and Radarr without fuss. The rest are mostly the same job in different wrappers: Transmission and its remote GUIs, Deluge, BiglyBT, KTorrent for KDE, Fragments for GNOME. Tribler stands out only because of its onion routing, which is a weird thing to bolt onto a torrent client. Gopeed, Motrix and Varia lean toward general download manager territory rather than pure BitTorrent. Nothing here closes a gap I actually have, and swapping a working qBittorrent for another client would be change for change's sake. I would say it is not worth it.

**For my projects:**
- homelab-2nd: replace qBittorrent in the arr-stack with one of these clients. Would fit if qBittorrent already runs in arr-stack and none of these close a gap I actually have.

**Projects:**
- [qBittorrent](https://github.com/qbittorrent/qBittorrent): QBittorrent BitTorrent client. Contribute to qbittorrent/qBittorrent development by creating an account on GitHub.
- [Gopeed](https://github.com/GopeedLab/gopeed): A fast, modern download manager for HTTP, BitTorrent, Magnet, HlS(m3u8), FTP and ed2k. Cross-platform, built with Golang and Flutter.
- [Motrix](https://github.com/agalwood/Motrix): A full-featured download manager.
- [BiglyBT](https://github.com/BiglySoftware/BiglyBT): Feature-filled Bittorrent client based on the Azureus open source project - BiglySoftware/BiglyBT.
- [Tribler](https://github.com/Tribler/tribler): Privacy enhanced BitTorrent client with P2P content discovery - Tribler/tribler.
- [Transmission](https://github.com/transmission/transmission): Official Transmission BitTorrent client repository - transmission/transmission.
- [KTorrent](https://github.com/KDE/ktorrent): Powerful BitTorrent client.
- [Fragments](https://gitlab.gnome.org/World/Fragments): World / Fragments · GitLab.
- [Varia](https://github.com/giantpinkrobots/varia): Download manager that supports regular downloads, torrents and videos.
- [TrguiNG](https://github.com/openscopeproject/TrguiNG): Remote GUI for Transmission torrent daemon. Contribute to openscopeproject/TrguiNG development by creating an account on GitHub.
- [Deluge](https://deluge-torrent.org/): [BOT-WALL].
- [PikaTorrent](https://github.com/G-Ray/pikatorrent): Pick a Torrent, stream and download on all your devices - G-Ray/pikatorrent.
- [Tremotesf](https://github.com/equeim/tremotesf2): Remote GUI for transmission-daemon. Contribute to equeim/tremotesf2 development by creating an account on GitHub.
- [Planetary](https://github.com/mveinot/transmission-control): A remote GUI client for Transmission built in Qt/C++. Inspired by Transmission Remote GUI. - mveinot/transmission-control.

## 4. Defalto - customer relationship management software - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2019/03/crm-customer-relationship-management-business-sales-marketing-system-concept2.jpg)
**Project:** [defalto](https://github.com/IT-Solutions4You/defalto)
**Source:** https://www.linuxlinks.com/defalto-customer-relationship-management-software/ · **Karakeep:** `sivw9zsq0opyxqbo7gbwjjoa`

**In short:** Defalto is a vtiger-derived CRM written in PHP and JavaScript, free under AGPL v3.0. I would say it is not for me, none of my projects need a CRM.

**Key points:**
- Derived from vtiger CRM, developed by IT-Solutions4You s.r.o.
- Free and open source under GNU AGPL v3.0 and vtiger CRM Public License v1.0
- Written in PHP and JavaScript
- Leads, contacts, organisations, sales opportunities, quotations, invoices, support tickets, project management
- Modular architecture with user permissions and customisable views

**Details:** Defalto is a customer relationship management system built on top of vtiger CRM. It gives one centralised place for business transactions, customer interactions and work across departments, with interconnected modules so an organisation record pulls in documents, correspondence, products and support requests without switching apps. Administrators can configure which modules users see and shape the interface around each team's responsibilities. The feature list is the usual CRM spread: lead qualification and conversion, sales tracking, marketing campaigns, quotations and invoices, product catalogues with pricing, purchase costs and margins, support tickets, calendar and activity management, project tasks, mail and document management. It is a lot of surface area for a PHP app, and I would say it is more than I would want to maintain. Fine for a small business that needs a self-hosted CRM, but that is not me.

**For my projects:** Nothing for my projects, a customer relationship and lead-management job, and none of my projects track customers or sales.

## 5. One-year update on Meta’s compliance with Australia’s social media ban, by Meta Newsroom
![](https://about.fb.com/wp-content/uploads/2021/10/meta-social-16x9-1.jpg?w=1200)
**Source:** https://about.fb.com/news/2026/12/one-year-update-on-metas-compliance-with-australias-social-media-ban/ · **Karakeep:** `zq9okw4cit8ol8z5qomwu69u`

**In short:** Meta's one-year compliance update on Australia's under-16 social media ban: over 1.5 million Facebook and Instagram accounts removed, with AI detection, reporting and re-registration blocking all strengthened through 2026. It is a policy press release, not a tool, so there is nothing for me to run.

**Key points:**
- From December 2025 to 30 November 2026, Meta removed access to over 1,530,000 Facebook and Instagram accounts in Australia assessed as belonging to under-16s
- Breakdown: 1,059,000 Instagram accounts and 477,000 Facebook accounts
- Includes over 500,000 accounts removed during the initial rollout from 4-11 December 2025
- Cumulative total is up from more than 750,000 reported in the August 2026 update covering removals up to 30 June 2026
- Improvements through 2026: proactive AI enforcement, easier reporting for parents and community, AI-supported review of reports, stronger re-registration prevention
- Antigone Davis, vice president and global head of safety for Meta, quoted

**Details:** Meta published this on 6 December 2026 ahead of the first anniversary of Australia's social media ban on 10 December. The figures are Facebook and Instagram accounts in Australia, not individual people, and one person may hold more than one account. Meta says understanding age online is not a one-off check and that compliance is a multi-layered process it will keep refining, with reporting to the eSafety Commissioner continuing.

It is a compliance announcement, not software. Nothing to install, no API, no model weights, no self-hosted path. I read about it, I did not try anything, and there is no service in my projects it would replace or sit next to.

**For my projects:** Nothing for my projects, It is a compliance announcement, not software, and no service in my projects does age verification or account removal.

## 6. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/cairo-dock-3-7-improves-cosmic-and-wayfire-support-drops-gnome-50-support · **Karakeep:** `vq3h7b57cbg4ocjzsi0hkht5`

**In short:** Cairo-Dock 3.7 is a desktop dock release with better Wayfire and COSMIC support, but nothing in my stack has a dock-shaped gap.

**Key points:**
- Cairo-Dock 3.7 was released on December 6th, 2026
- Adds window overlap tracking on Wayfire and COSMIC desktops
- Adds Wayland support for the Xgamma plugin via wlr_gamma_control
- Drops X11 session support for GNOME 50 and later
- Stores Mail plugin passwords in the system keyring instead of plaintext
- Unifies desktop integration plugins into one plugin

**Details:** Cairo-Dock 3.7 is a major update for the open-source GNU/Linux dock, coming a year after 3.6. It adds Wayfire and COSMIC window overlap tracking, Wayfire keybindings, and basic Wayland support for the Xgamma plugin, which requires wlr_gamma_control. It also scales the dock differently on Wayland and X11, improves minimize positions, and improves integration with Xfce, Cinnamon, and MATE. The release removes proxy settings because it now always uses the system proxy, moves Mail plugin passwords into the system keyring, and unifies desktop integration plugins into one plugin. For GNOME 50 and later, the X11 session no longer works, so the developers recommend a supported Wayland desktop or Xfce, Cinnamon, or MATE on X11. The Global menu plugin is promoted to stable, new dependencies support Wayfire keyboard shortcuts, and the minimum required GLib version is now 2.40. It is available as a source tarball from GitHub.

**For my projects:** Nothing for my projects, a desktop dock for Linux desktop environments, and nothing in my stack has a dock-shaped gap.

## 7. CWIST - C web framework and application server - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2026/01/036-framework.png)
**Project:** [CWIST](https://github.com/c4punks/CWIST)
**Source:** https://www.linuxlinks.com/cwist-c-web-framework-application-server/ · **Karakeep:** `clcqqqaoorna4hfhylblkjkd`

**In short:** CWIST is a C web framework and application server with HTTP/1.1, HTTP/2 and HTTP/3 over QUIC, WebSockets, WebTransport, SQLite ORM, gRPC, WebAssembly and post-quantum TLS. It is MIT licensed and built for native control, but it has no natural home in my projects.

**Key points:**
- C web framework and application server, MIT License, by C4Punks contributors
- HTTP/1.1, HTTP/2 and HTTP/3 using QUIC, plus WebSocket and WebTransport
- Event-driven reactor (io_uring, epoll, kqueue) or thread-pool server mode
- Integrated SQLite with ORM and migrations, HTML templates, JWT sessions, CSRF and rate limiting
- gRPC, Protocol Buffers codegen, OpenAPI generation, post-quantum TLS key exchange
- WebAssembly support for WASI and browser Service Workers, embedded in-memory or raw-lwIP targets

**Details:** CWIST is a web framework and application server for networked applications written in C, combining routing, middleware, database access and response generation. It targets native libraries and explicit resource control rather than a managed runtime, and routes can be shared across native servers, WebAssembly and selected embedded systems, with transport capabilities differing by target.

The feature list is long for a single project: HTTP/3 over QUIC, real-time transports, deferred response handling outside the reactor, SQLite ORM with migrations, session management with signed cookies and JWTs, security middleware, structured logging and metrics, and health-check endpoints. It runs on Linux, macOS and BSD. I read about it rather than running it, so I cannot speak to how stable any of that is in practice.

It is interesting as a piece of engineering, but nothing in my projects calls for a C web framework. star-office and openchamber already exist as small web apps and there is no reason to rewrite them.

**For my projects:** Nothing for my projects, It is a C web framework, and my small web apps already run on their existing stacks, so there is no service it replaces or extends.

## 8. OpenAI and Anthropic Found Weaknesses in Web Crypto #chrome #cryptography #cybersecurity, by Better Stack
![](https://i.ytimg.com/vi/FbnJ549PtT0/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/FbnJ549PtT0 · **Karakeep:** `vkho5p2w0p3xr6f236bovl3l`

**In short:** OpenAI and Anthropic found weaknesses in the maths behind common elliptic curves, and Chrome will stop trusting affected certificate authorities from March 15th. I would say it is worth checking your own certificate chain before then.

**Key points:**
- OpenAI and Anthropic found weaknesses in cryptography protecting the internet while testing unreleased models
- The weaknesses are in underlying mathematics that have always existed, so there is no patch, only migrating algorithms
- Google will stop Chrome trusting certificate authorities using one common elliptic curve from March 15th
- 27.5% of November's new HTTPS certificates were signed by keys on that curve
- Nadim Cobesi thinks every 256-bit elliptic curve is partially weakened and migration should happen within two to three years
- Let's Encrypt's chain uses the larger 384-bit curve and should not be affected

**Details:** The labs say the flaws sit in the underlying maths and have always been there, so there is no patch, only moving to a different algorithm. The new post-quantum standards are not affected and the weaknesses are not an immediate threat to the public. Mozilla understands there has been a substantial advance in classical cryptanalysis, meaning an attack on normal computers rather than quantum ones. Google went further: from March 15th Chrome will stop trusting certificate authorities whose keys use one of the most common elliptic curves on the web, and Google Trust Services has paused issuing those keys and will revoke all intermediate keys on that curve within 90 days. The reason certificate authorities matter is that whoever holds one can sign a certificate for any website, and even a stronger key on your own server does not help if the authority above it is weak. So if you run a website, check whether any certificate in your chain uses one of those authority keys and swap it before March 15th.

**For my projects:** Nothing for my projects, no service in my projects manages certificate authority trust or elliptic curve crypto, so there is nothing to replace or extend.

## 9. Researchers Just Broke BitLocker’s PIN Lockout #bitlocker #encryption #cybersecurity, by Better Stack
![](https://i.ytimg.com/vi/IyNVc4NYDa8/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/IyNVc4NYDa8 · **Karakeep:** `op0m4n6mdvyst1sc7tgmyeef`

**In short:** Researchers found a way to speed up BitLocker PIN guessing by tampering with flash chip counters, but it needs physical access to an opened laptop for weeks.

**Key points:**
- A 6-digit BitLocker PIN worst case drops from about 19 years to about 20 days.
- The attack reached about 34 guesses per minute on a Framework laptop instead of one every 10 minutes.
- It needs the laptop in hand, opened up, with a custom board wired in for up to three weeks.
- It covers AMD machines and Intel machines with Winbond flash.
- An 8-digit PIN pushes the worst case to about 6 years.

**Details:** BitLocker is Windows disk encryption, and an optional pre-boot PIN is checked by the TPM. Normally the TPM locks out after 32 wrong guesses and allows one try every 10 minutes. On many modern PCs the TPM runs as firmware inside the processor and stores its wrong-guess count on motherboard flash. A TU Berlin team wired a cheap custom board to that flash chip and reset or swallow the count, bypassing RPMC protections in two ways. On a Framework laptop that made about 34 guesses a minute, so a 6-digit PIN falls in about 20 days worst case. A 4-digit Windows Hello PIN fell in 40 hours instead of 69 days. AMD plans firmware updates with target dates running to February, Winbond is still looking into it, and Microsoft called the Hello report moderate severity with no CVE. For most people the answer is not to panic unless someone can take the laptop for weeks; the paper's own tip is an 8-digit PIN.

**For my projects:** Nothing for my projects, pre-boot disk encryption PIN protection is a Windows-only attack technique needing physical hardware access, not software I can run, and nothing in my projects uses BitLocker.

## 10. Overleaf - collaborative LaTeX editor - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/08/text-editor-tools.jpg)
**Project:** [overleaf](https://github.com/overleaf/overleaf)
**Source:** https://www.linuxlinks.com/overleaf-collaborative-latex-editor/ · **Karakeep:** `j8nnj6qvx358o2crmi83sqy4`

**In short:** Overleaf is a web-based LaTeX editor with real-time collaboration and a self-hosted Community Edition under AGPL v3. I would say it is a complete tool for academic writing, but nothing in my projects needs LaTeX, so it stays on the shelf.

**Key points:**
- Web-based LaTeX editor for papers, theses, reports and books, combining source editing, compilation and PDF viewing
- Real-time collaborative editing with simultaneous multi-author work
- Self-hosted Community Edition under GNU AGPL v3, plus a hosted service and commercial Server Pro
- Written in JavaScript and TypeScript by the Overleaf Team
- Features include BibTeX/BibLaTeX, visual editing, project history, templates and source-to-PDF sync

**Details:** Overleaf puts the whole LaTeX workflow in a browser: a source editor with syntax highlighting and autocomplete, an integrated compiler, a built-in PDF viewer, and source-to-PDF sync to jump between code and output. It supports real-time collaboration so multiple authors can edit one manuscript at once, and it handles BibTeX and BibLaTeX, multi-file documents, templates and project history. The Community Edition is free and open source under AGPL v3 and can be self-hosted, while the hosted service and Server Pro add more on top. I read about this rather than ran it, so I cannot speak to how heavy the self-hosted stack is, but the feature list is complete and the licensing is honest. It is a mature tool, just not one I have a job for.

**For my projects:** Nothing for my projects, No project has a LaTeX or academic writing job, so there is nothing for it to replace or extend.

## 11. Claude Code Can Watch Videos Now… Sort Of #claude #ai #programming, by Better Stack
![](https://i.ytimg.com/vi/XecpPidFoFA/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/XecpPidFoFA · **Karakeep:** `jw121xjds9aog7lkk9awbv3j`

**In short:** Clippy is a Claude Code plugin that claims to let Claude watch videos, but by default it only pulls captions with YTDLP and never looks at a frame. I would say it is transcript-only unless you opt into their cloud, which is not worth it.

**Key points:**
- Plugin called Clippy for Claude Code
- Claude cannot natively watch video files, only screenshots
- By default uses YTDLP to pull captions, no frames viewed
- Default mode sends nothing off the machine
- The sync flag needs a Clippy account and their server picks the frames
- A comment in the code admits it is transcript only

**Details:** So I read about this plugin and the honest answer is that Claude does not actually see the video. For most videos it just reads the captions. You can also hand it YouTube and Loom links, but by default it never looks at a single frame. It uses YTDLP to pull the captions and that is it. The devs know this, there is a comment in the code saying a local only run stays transcript only. If you want frames from a link you need the sync flag, which needs a Clippy account, and then their server decides which frames to take. By default though nothing is leaving the machine, which is the one part I like. I would say it is fine for grabbing a transcript, but calling it watching a video is a stretch.

**For my projects:**
- morning-brew: sit next to Parakeet as a caption fallback for YouTube and Loom links in the transcript step. Would fit if it only reads captions locally, and frames need the Clippy account and cloud sync.
