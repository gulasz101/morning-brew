---
date: 2026-12-06
slug: 2026-12-06-morning-brew
tags: Native PC Ports, Game Emulation, Retro Gaming, Nintendo 64, Dolphin Emulator, Screen Recordings, AI Coding Assistants, Clipy, Video Analysis, Claude Code, Portal 2, Valve, Programming, Code Review
---

Morning Brew for 2026-12-06: 36 items written from 44 hoarded bookmarks and feeds, 8 dropped after a failed retry.

### RSS

## 1. Native PC ports are so good that I’ve stopped emulating my favorite N64, GameCube, and Wii games, by XDA
![](https://static0.xdaimages.com/wordpress/wp-content/uploads/wm/2026/12/the-legend-of-zelda-twilight-princess-dusklight-pc-port-with-dlss-5.jpg?w=1600&h=900&fit=crop)
**Source:** https://www.xda-developers.com/native-pc-ports-are-so-good-i-dont-emulate-my-n64-gamecube-and-wii-games/ · **Karakeep:** `bl2ht1nwdo7eq4kxuwcyi0nw`

**In short:** A writer has switched from emulating N64, GameCube and Wii games to native PC ports built from decompilation work. It reads as gaming nostalgia, nothing I would run.

**Key points:**
- Ship of Harkinian runs Ocarina of Time natively on PC with uncapped frame rates, high-res rendering, modern controller support, widescreen and quality-of-life improvements
- Many native projects are based on decompilation or recompilation that reconstructs the original game logic for modern platforms
- Native ports launch like any PC title with no emulator profile, graphics backend or shader cache to configure
- Emulation remains more versatile: Dolphin reproduces a full GameCube or Wii environment with granular control over resolution, shaders, aspect ratio and patches
- RetroArch is still used by the author on phone, tablet and laptop where native ports are unavailable

**Details:** Samarveer Singh writes that native PC ports have reached a point where firing up an emulator feels like unnecessary work. Projects such as Ship of Harkinian for Ocarina of Time and Ghostship for Super Mario 64 run the original logic natively with modern conveniences like ultrawide support, texture mods and proper controller input. The author notes that emulation is still technically better in some ways, since Dolphin offers full environment accuracy and RetroArch covers mobile devices. Native ports also only exist where decompilation projects have matured, and Nintendo's back catalog is large. The piece is opinion and gaming culture, with no software I could deploy.

**For my projects:** Nothing for my projects, No deployable software for my projects; it is gaming nostalgia about native console ports.

**Spark (homelab-2nd):** OpenPharaoh could be shipped as a native PC port in the Ship of Harkinian style instead of only a browser build, reusing the decompilation work already in Osiris

## 2. Claude Code Can Now “Watch” Videos... But There’s a Catch, by Better Stack
![](https://i.ytimg.com/vi/njPRcmuwZrA/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=njPRcmuwZrA · **Karakeep:** `gwopz559gze9dti5baxm8fez`

**In short:** Clippy is a Claude Code plugin that turns a video into a markdown file of transcript plus screenshots at key moments, so Claude can effectively read a video without uploading it. Local mode is free and runs everything on device, but sync and frames for links cost a paid plan.

**Key points:**
- Clippy is a Claude Code marketplace plugin plus an NPX command line tool, with a CC0 AREC markdown spec
- Local mode runs on device: Whisper-style speech model (~100 MB), 35 MB speech package, FFmpeg for frames, nothing uploaded
- For YouTube and Loom links it defaults to transcript-only via YT-DLP; frames need the sync flag and a Clippy account
- Paid Pro is $9/month or $72/year; free plan is a 7-day trial; local mode itself costs nothing
- Sync uploads transcript, frames and the markdown file to Clippy's server; custom transcription keys send audio to that provider instead
- Repo has over 4,000 forks but under 2,000 stars, 80+ open issues, and no published token-per-minute cost

**Details:** Clippy's trick is picking moments rather than feeding every frame. It transcribes the video, finds key moments, grabs a screenshot at each with FFmpeg, and writes it all into one AREC markdown file with timestamps and images that Claude reads through its single read tool.

The interesting bit is the recorder: Clippy's own app saves where you clicked and where the pointer stopped, so a bug video literally tells the tool where to look. The plugin alone, which is what the author used, has none of that pointer data.

For a non-code video like a product launch, it still produced a full summary of topics covered. The skill also tells Claude to say so when the transcript misses something visible but never spoken.

It is new and rough: no token cost published, so measure before scaling, and the free Homebrew name collides with an unrelated clipboard manager.

**For my projects:**
- morning-brew: sit next to Parakeet in the transcribe step, turning each source video into a markdown file with transcript plus screenshots at key moments instead of audio-only text. Would fit if no published token cost, and frames for links need the sync flag plus a paid Clippy account.

**Spark (morning-brew):** zwhisper recordings could feed through Clippy to produce a markdown practice log with screenshots at the moments the pointer stopped

## 3. Valve’s Leaked Code Is Unhinged #valve #portal2 #programming, by Better Stack
![](https://i.ytimg.com/vi/pqvI7aUxebE/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/pqvI7aUxebE · **Karakeep:** `qdvs5urialni6j0hb9ki6ay1`

**In short:** A short about Portal 2's leaked source code and the apologetic comments Valve's devs left inside it. Fun, not useful.

**Key points:**
- Portal 2 full source code leaked, almost 17,000 files
- The video focuses on developer comments: apologies, warnings, code reviews, escape plans
- Examples include a Steam API comment ('this is really really bad, we're sorry') and a portals file letter
- Half-Life 2 sniper code has a back-and-forth between Gary and another dev
- Source is a Better Stack YouTube Short

**Details:** So Valve's code leaked and the interesting part is not the code, it's the notes. Developers apologising to whoever reads it next, warnings about nested portal structures, one dev replying 'Gary, yes this sucks' with a smiley. There's even an escape plan where someone hopes their UI code is so bad they never get asked to write UI again. I would say it's a little bit sad too, because with LLMs writing more and more of our code, comments like this probably won't get left anymore. Still, it's a fun watch, not something I'd build on.

**For my projects:** Nothing for my projects, It is a video about leaked developer comments, not software I could run, and none of my projects has a job for that kind of commentary.

**Spark (code-factory):** Keep a small repo of notable developer apologies and warnings found in upstream source, surfaced as a reading list for stage agents.

## 4. LXQt Archiver - lightweight Qt archive manager - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/10/Archive-Managing.png)
**Project:** [lxqt-archiver](https://github.com/lxqt/lxqt-archiver)
**Source:** https://www.linuxlinks.com/lxqt-archiver-lightweight-qt-archive-manager/ · **Karakeep:** `nv3irbjqyv25df7uf9sms283`

**In short:** LXQt Archiver is a lightweight Qt-based GUI for browsing and editing compressed archives; it is desktop software, so it does not land in my homelab.

**Key points:**
- Developed as part of the LXQt desktop environment, but desktop-agnostic
- Graphical frontend to external archiving utilities, with no built-in compression algorithms
- Supports 7z, ZIP, RAR, ARJ, ACE, ALZip, CAB, CPIO, LHA, ZOO and TAR variants
- Read-only access to Debian and RPM packages plus ISO images
- GPL v2.0, written in C and C++
- Developer: Hong Jen Yee and the LXQt developers

**Details:** LXQt Archiver lets you browse an archive like a normal directory tree, add, rename, move or delete entries, and extract selected files or the whole archive without unpacking it first. It can also test integrity, filter contents by filename, handle password-protected archives and create multi-volume archives. The supported formats depend on the external tools installed, which keeps the application itself small. It runs on Linux and BSD. I read about it rather than running it, so this is a description from the article and my judgement on fit.

**For my projects:** Nothing for my projects, archive management is not a job any of my projects has, so a desktop archive manager does not land.

## 5. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/9to5linux-weekly-roundup-december-6th-2026 · **Karakeep:** `sm8b2af8lc5cau25bomssbjh`

**In short:** This is the 321st 9to5Linux weekly roundup for the week ending December 6th, 2026, listing distro and package releases rather than one tool. It is handy as a scan, but I would not call it a fit for anything I run.

**Key points:**
- Published by Marcus Nestor on December 6th, 2026.
- Covers the 321st weekly roundup.
- Lists distro releases such as 4MLinux 53.0, Alpine Linux 3.25, Armbian 26.11, MocaccinoOS 26.12, Slax Linux 2026.12, Ultramarine 45, Parrot OS 7.5, Mabox Linux 26.11, and Arch Linux 2026.12.01.
- Lists software releases such as KDE Plasma 6.8.4, COSMIC 1.12, Firefox 161.0.1, OpenSSL 4.1.1, Wireshark 5.0, FreeCAD 26.3, Calibre 9.20, PeaZip 11.5, and Ventoy 1.1.19.
- Also notes kernel end of life for the last Linux 5.x kernels, Fortnite via Proton, and the TUXEDO InfinityBook Pro 14 Gen11 AMD laptop.

**Details:** It is a roundup page, so the value is in the list: a lot of releases in one place, from distros to kernels, desktops, apps, and drivers. I read it as a scan of the Linux week, not as a thing I would install or run. The useful part is seeing names and versions together, like OpenSSL 4.1.1, Firefox 161.0.1, and the various LTS kernels, but there is no single project here that changes a service in my homelab. It is a little bit wonky as a source for decisions because it is mostly headlines and download links, and the Cloudflare page itself is a bit of a bummer when it shows only "Just a moment..." before the content. So yeah, that's that.

**For my projects:** Nothing for my projects, It is a weekly release roundup rather than software I could run, so no service in my homelab or projects matches.

## 6. gperftools - memory allocator and performance profiling tools - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/08/002-process.png)
**Project:** [gperftools](https://github.com/gperftools/gperftools)
**Source:** https://www.linuxlinks.com/gperftools-memory-allocator-performance-profiling-tools/ · **Karakeep:** `ondoc54af1nrui8vb9ysf4fq`

**In short:** gperftools is the old Google Performance Tools repackaged as open source C++ allocator and profiler. I would say it is only useful if you are profiling native C++ code.

**Key points:**
- Originally known as Google Performance Tools
- Bundles TCMalloc for multithreaded allocation
- Heap and statistical CPU profiling
- Analysed with the separate pprof tool
- BSD 3-Clause licence, written in C++
- Runs on Linux, FreeBSD, macOS and Windows

**Details:** gperftools, originally Google Performance Tools, bundles TCMalloc with heap and CPU profiling for native applications. It can attribute allocations to call stacks, snapshot heap profiles at allocation intervals, compare them, and sample CPU statistically. Profiling can be enabled by linking or preloading where supported, and pprof handles analysis separately. It is free and open source under the BSD 3-Clause licence, written in C++, and runs on Linux, FreeBSD, macOS and Windows with platform limits. I have not run it, so I am judging from the feature list. It looks solid for C++ work and overkill for my Python and agent stack. So yeah, that's that.

**For my projects:** Nothing for my projects, Native C++ heap and CPU profiling is not a job any of my projects has today.

## 7. 11 Best Free and Open Source Terminal-Based Podcast Tools - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2021/08/podcast_neon_2.jpg)
**Source:** https://www.linuxlinks.com/best-free-open-source-terminal-based-podcast-tools/ · **Karakeep:** `bvzlqmk9vy8zqr63u7euwn5s`

**In short:** LinuxLinks rounds up eleven open source terminal-based podcast tools, from Rust players to cron-driven downloaders. Nothing here fits my projects, since none of them run a podcast client.

**Key points:**
- Roundup of 11 free and open source terminal-based podcast tools
- Includes termusic, castero, podliner, podcast-dl, castget, Podbit, Hullcaster, podget, Gocaster and others
- Covers players, downloaders and RSS enclosure fetchers
- Article updated to reflect a recent LinuxLinks announcement
- GUI tools are covered in a separate roundup

**Details:** The article is a curated list rather than a deep review. It names eleven tools spanning Rust, Python and Go, ranging from full terminal players like castero and podliner to simple downloaders like castget and podcast-dl, plus cron-friendly aggregators like podget. Each tool gets a portal page with a fuller description and screenshots. The honest read is that this is a discovery piece: if you want a TUI podcast client on Linux, there is plenty to try, but nothing here is a server component or a pipeline stage.

**For my projects:** Nothing for my projects, podcast client job, and nothing in my projects runs or needs one.

**Projects:**
- [termusic](https://github.com/tramhao/termusic): Music Player TUI written in Rust. Contribute to tramhao/termusic development by creating an account on GitHub.
- [FlexGet](https://www.flexget.com/): Home | FlexGet.
- [castero](https://github.com/xgi/castero): TUI podcast client for the terminal. Contribute to xgi/castero development by creating an account on GitHub.
- [podliner](https://github.com/timkicker/podliner): Podcasts in any terminal. Fast, clean, offline. Contribute to timkicker/podliner development by creating an account on GitHub.
- [podcast-dl](https://github.com/lightpohl/podcast-dl): A humble CLI for downloading and archiving podcasts. - lightpohl/podcast-dl.
- [poddl](https://github.com/freshe/poddl): Podcast Downloader - Download all podcasts / episodes from an RSS-feed - freshe/poddl.
- [castget](https://github.com/mlj/castget): A simple, command-line based RSS enclosure downloader, primarily intended for automatic, unattended downloading of podcasts. - mlj/castget.
- [Podbit](https://github.com/ejv2/podbit): Podboat - Improved. Contribute to ejv2/podbit development by creating an account on GitHub.
- [podget](https://github.com/dvehrs/podget): Podcast aggregator optimized for running as a scheduled job (i.e. cron) on Linux - dvehrs/podget.
- [Gocaster](https://github.com/amurru/gocaster): A simple TUI podcast client written in Go. Contribute to amurru/gocaster development by creating an account on GitHub.

## 8. Final Linus Torvalds Crash Out Of 2026, by Brodie Robertson
![](https://i.ytimg.com/vi/Ge5oTDQjRMo/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=Ge5oTDQjRMo · **Karakeep:** `m0msi0797hvzitvlvk9c2cc8`

**In short:** Brodie Robertson covers Linus Torvalds' late-2026 rant about a 41,197-line EXT4 patch set submitted during the Linux 7.4 RC window, much of it AI-generated. It is a culture story, and there is nothing here I can run.

**Key points:**
- Brodie Robertson video about a late-2026 Linus Torvalds mailing-list rant
- The patch set came from Theodore Tso and about 20 other developers
- It touched EXT4 and added 41,197 insertions
- Much of the work was AI-generated bug fixes and K unit tests
- It was submitted during release candidate 5, close to Linux 7.4
- Linus accepted it this time but warned he may ignore similar sets next time

**Details:** The video is about kernel development process rather than a tool. Brodie Robertson explains that Theodore Tso submitted a large EXT4 patch set during the Linux 7.4 release candidate window, including 41,197 insertions and a lot of AI-generated fixes and tests. Linus Torvalds objected that this was too much work for the RC period, where things should be slowing down and only serious fixes should land. Brodie's point is that the rule against giant RC patch sets is not really enforced, so developers keep doing it. Ted Ts'o apologised and agreed to use a separate branch, and Linus gave a warning rather than rejecting the patch. I would say it is an interesting process rant, but it does not change anything I build.

**For my projects:** Nothing for my projects, a kernel development process rant with no runnable artifact, so nothing in my projects has that job.

## 9. Flang - LLVM Fortran compiler - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/05/7002417-devops.jpg)
**Project:** [flang](https://github.com/llvm/llvm-project/tree/main/flang)
**Source:** https://www.linuxlinks.com/flang-llvm-fortran-compiler/ · **Karakeep:** `c4oqunpuecnnk77vxqzvo1ko`

**In short:** Flang is the LLVM project's Fortran frontend, parsing and compiling Fortran to native code via FIR and HLFIR on MLIR, with OpenMP support, under Apache 2.0 with LLVM Exceptions. I would say it is a solid compiler for people who write Fortran, which is not me.

**Key points:**
- Fortran frontend for the LLVM compiler infrastructure, developed by LLVM Project contributors
- Multi-stage pipeline with Fortran Intermediate Representation (FIR) and High-Level FIR (HLFIR), both built on MLIR
- OpenMP support for shared-memory parallel programming
- Cross-platform: runs on Linux and macOS
- Apache License 2.0 with LLVM Exceptions, written in C++

**Details:** Flang is the Fortran compiler that lives inside the LLVM project now, separate from the older Classic Flang. It handles parsing, semantic analysis, preprocessing and linking, generates native machine code through LLVM, and keeps Fortran-specific constructs in FIR and HLFIR before lowering to LLVM IR. It supports modules, derived types, arrays, procedures, legacy extensions and OpenMP, plus runtime support for Fortran I/O. None of my projects compile Fortran, so this is a compiler to note rather than one to run. If I ever needed Fortran on the cluster it would be a candidate, but that day is not today.

**For my projects:** Nothing for my projects, no project compiles Fortran, so a Fortran frontend has no job to do in my stack.

## 10. This 22 MB AI Can See Everything! (Mirage), by Better Stack
![](https://i.ytimg.com/vi/XkRKOwDfSZE/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=XkRKOwDfSZE · **Karakeep:** `j77804axt4dgkx3hwwewfjb9`

**In short:** Mirage is a 22 MB vision model from Cactus Compute that does detection, segmentation, OCR and structured scene answers in one pass, all on device, but the test results here are disappointing.

**Key points:**
- Released 6 November by Cactus Compute, Apache 2.0, including runtime binaries
- 51 million parameters, roughly 22 MB, most weights at 2 bits
- Single image in, one structured JSON record out: scene, objects with boxes, masks, OCR, relations, forms
- Runtime targets 17 platforms including Linux, Windows, Android, iOS and WebAssembly
- Cactus claims 74 ms on a Galaxy S26 NPU and 107 ms on its CPU
- OCR covers Latin script only

**Details:** Mirage tries to replace the usual stack of an object detector, an OCR engine, a segmentation model and a vision language model with one small file. The encoder runs a 512 pixel image down to a 16 by 16 grid, then specialised heads handle boxes, masks, text regions and an eight-layer decoder writes the JSON, referring back to already detected boxes instead of spelling them out.

The webcam test on an M2 Max ran at 120 to 210 ms per frame, roughly six or seven frames per second, and it was good at obvious things like people, hands and objects held to the camera, plus some OCR. But labels flickered frame to frame, a mug became a box or a candy cane, a mouse became a green Apple, and masks leaked across faces. The forms feature was the weakest part: on three desk photos it picked blank for messiness every time, counted zero mugs each time and said the laptop was open even when there was none. No standard benchmark scores are published yet.

**For my projects:** Nothing for my projects, No project has a vision, detection or OCR job, so there is nothing for Mirage to sit next to.

**Spark (ideogram4-local):** Matejko could use Mirage to check a generated image for stray text, extra hands or obvious scene errors before it reaches the Image Studio board.

## 11. Unlimited SVG - OCR Learns to Draw, by Sam Witteveen
![](https://i.ytimg.com/vi/Fz2aDazr-B4/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=Fz2aDazr-B4 · **Karakeep:** `qxyi7b0nt4l9cxz3c8m8t8wj`

**In short:** Baidu's Ernie Team released Unlimited SVG, a 3B-parameter MoE model built on DeepSeek OCR that turns images into layered, editable SVGs instead of tracing pixels. It is MIT licensed and small enough to run on consumer GPUs, but it is stylised rather than photorealistic.

**Key points:**
- From Baidu's Ernie Team; code and open weights MIT licensed
- About 3 billion parameters total, roughly 0.5 billion active per token
- Built on DeepSeek OCR: 2048x2048 input compressed to 1024 vision tokens, MoE decoder on the output side
- Input padded to a square with grey bars; Baidu recommends temperature 0 to 0.3 for drawings and diagrams
- Outputs can reuse the same ID twice, so strict SVG renderers may drop parts of the drawing
- Technical report and training data details still unpublished

**Details:** The interesting bit is the flip of DeepSeek OCR's trick. Where that model stored text as images to save tokens, this one takes an image, squeezes it into a short set of vision tokens, and writes out structured SVG code stroke by stroke. Baidu's pitch is that it works out objects, outlines, colours and relationships, then redraws them into layers rather than tracing pixels. So a floor plan comes out as real editable text and geometry sitting on its own layers, not a flattened image.

The catch is fidelity. It is good for diagrams, floor plans, charts and logos, where the output looks clean. For photos and busy app screens it turns into something cartoonish and stylised. There are also small practical gotchas: the square padding means cropping the viewBox afterwards, duplicate IDs in the XML, and setting it up on something like vLLM if you want to run it at scale. The GB300 the demo ran on is overkill, consumer cards are fine, though older ones may struggle.

Baidu say the bigger idea is exact geometry, with robotics and SLAM as downstream uses. For now it is a neat tool for vectorising clean technical drawings, and the compression approach is the part worth watching.

**For my projects:**
- ideogram4-local: sit next to the Image Studio as an image-to-SVG step for diagrams, floor plans and logos. Would fit if needs a serving runtime such as vLLM, and Apple Silicon support is not stated.

## 12. Fidus Writer - collaborative academic word processor - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/08/text-editor-tools.jpg)
**Project:** [fiduswriter](https://github.com/fiduswriter/fiduswriter)
**Source:** https://www.linuxlinks.com/fidus-writer-collaborative-academic-word-processor/ · **Karakeep:** `v8wocsaani904xy60wl2skyk`

**In short:** Fidus Writer is a self-hosted web word processor for academic writing with real-time collaboration and citation handling. It looks capable, but I do not have a writing workflow it would slot into.

**Key points:**
- Web-based academic word processor built in JavaScript and Python
- Real-time collaborative editing with comments and tracked changes
- Integrated bibliography manager with BibLaTeX, CSL, RIS, EndNote XML, Citavi XML, ENW and NBIB imports
- Supports CSL citation styles and mathematical formula editing
- Exports to PDF, EPUB, HTML, LaTeX, DOCX, ODT and JATS XML
- Licensed under GNU Affero General Public License v3.0

**Details:** It is aimed at research papers, theses and books, with semantic editing that keeps structure separate from presentation. The feature list is broad: collaborative editing, reference management, tracked changes, footnotes, figures, tables, code blocks and document templates. It can run on an organisation's own server, and it is free and open source. For my projects, the gap is not a missing word processor. Nextcloud covers files and photos, docs-mcp covers the documentation index, and nothing in the list asks for collaborative academic authoring. So it is interesting software, but not a real fit here.

**For my projects:** Nothing for my projects, collaborative academic authoring is not a job any of my projects has, so it does not land.

## 13. CWEB - full-stack C web framework - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2026/01/036-framework.png)
**Project:** [cweb](https://github.com/BenBohle/cweb)
**Source:** https://www.linuxlinks.com/cweb-full-stack-c-web-framework/ · **Karakeep:** `llintd7kuyr2kyq4rn1nhow3`

**In short:** CWEB is a full-stack C web framework with an HTTP server, routing, templates, caching and API docs. It is Apache 2.0, but I do not see a place for it in my stack.

**Key points:**
- Developer is Ben Bohle and the licence is Apache License 2.0.
- Integrated HTTP server supports HTTP/1.1 connections.
- Automatic routing maps requests to handlers, templates mix HTML with C, and server-side rendering is built in.
- In-memory file caching, a built-in file server, HTTP compression, cwagger API docs and an HTTP client are included.
- Command-line tools support project creation and management.

**Details:** CWEB bundles the usual full-stack pieces into one C codebase: HTTP server, routing, template engine, static file serving, caching, compression, logging, debugging and CLI project tools. cwagger generates API documentation from interfaces, and the HTTP client can call external services. I read about it, I did not run it, so I am judging the shape rather than the feel. It looks complete on paper and Apache 2.0 is a friendly licence. The catch is that I do not have a C web app to move, and my homelab services are already covered by their own stacks. So yeah, interesting framework, but not one I would pull in this month.

**For my projects:** Nothing for my projects, C web app hosting, and I do not have a C web app or service slot for it in the cluster.

## 14. They Built a Browser From Scratch... And It Works #ladybird #google #opensource, by Better Stack
![](https://i.ytimg.com/vi/qmwuVtXZ3Zc/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/qmwuVtXZ3Zc · **Karakeep:** `w0rfzkrp7trj4d9o6qc3gzk7`

**In short:** Ladybird is a new browser engine written from scratch, built by a nonprofit, and it went alpha on November 23rd. I would say it is worth knowing about if you build for the web, but it is not something I am going to deploy.

**Key points:**
- Three engines dominate the web today: Chrome, Safari, and Firefox; Edge, Brave and Opera are Chrome underneath
- Ladybird is a fourth engine, nonprofit and open source, written from scratch
- Went alpha on November 23rd
- The argument is that every independent engine is another check on whether your code follows the standard or just follows Chrome

**Details:** So the pitch is simple and I think it is a fair one. With Chrome everywhere, works on the web has quietly come to mean works in Chrome, and a second independent engine you can point at your own site is a useful way to catch the places where you are leaning on Chrome without realising it. That is a genuine contribution, and having one more engine around is good for the web in general. For my own use, though, it is a desktop browser and nothing in my projects needs a browser engine, so it is a watch item rather than a tool I will run.

**For my projects:** Nothing for my projects, A browser engine is not a service, CLI, library, agent tool or model that any of my projects runs, and none of them need rendering web pages.

## 15. BitBoxApp - hardware cryptocurrency wallet companion - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/11/markets-bitcoin.jpg)
**Project:** [bitbox-wallet-app](https://github.com/BitBoxSwiss/bitbox-wallet-app)
**Source:** https://www.linuxlinks.com/bitboxapp-hardware-cryptocurrency-wallet-companion/ · **Karakeep:** `nou0t814uzfqmznn6dxaqsvc`

**In short:** BitBoxApp is the desktop companion for BitBox hardware wallets, open source in Go, and it is not for me because none of my projects touch cryptocurrency.

**Key points:**
- Graphical companion for BitBox hardware wallets, by Shift Crypto AG
- Written in Go, Apache License 2.0, runs on Linux, macOS and Windows
- Supports Bitcoin, Litecoin, Ethereum and selected tokens
- Signing happens on the connected hardware device; watch-only mode works without it
- Optional Tor, WalletConnect, coin control, custom fees and firmware management
- Separate mobile Lightning wallet keeps spending keys on the phone

**Details:** So BitBoxApp is the desktop and mobile front end for BitBox hardware wallets. You check balances, prepare transactions and manage settings, but the actual signing stays on the device. It covers Bitcoin, Litecoin, Ethereum and some tokens, with multiple accounts, coin control, Taproot and SegWit addresses, custom fees, Tor and WalletConnect. There is also a mobile Lightning wallet that keeps its keys on the phone, which is a different trust model from the hardware-protected accounts.

It is free and open source, which is good, but the whole thing revolves around holding cryptocurrency. I have nothing that does that, so there is no slot for it anywhere.

So yeah, that's that.

**For my projects:** Nothing for my projects, hardware cryptocurrency wallet companion; none of my projects touch cryptocurrency, so there is no slot for it.

## 16. git-cliff - customisable changelog generator - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/01/Git-Clients.jpg)
**Project:** [git-cliff](https://github.com/orhun/git-cliff)
**Source:** https://www.linuxlinks.com/git-cliff-customisable-changelog-generator/ · **Karakeep:** `j3zbnejxmurektafrx76z4vl`

**In short:** git-cliff is a Rust CLI that turns Git history into changelogs, with Conventional Commits support and CI integration. I would say it is quite good for automated release notes.

**Key points:**
- Command-line tool generating changelogs from Git repositories
- Supports Conventional Commits spec, custom parsing rules via TOML/YAML config
- Tera template engine for custom output, regex filtering/grouping
- Automatically calculates semantic version increments
- Retrieves metadata from GitHub, GitLab, Gitea, Forgejo and Bitbucket
- Written in Rust, MIT or Apache 2.0 licence, cross-platform

**Details:** git-cliff converts commit history into structured release notes, cutting the manual work of preparing changelogs. It handles Conventional Commits out of the box but lets projects with different conventions define their own parsing rules, and config files can be shared through version control. Output is customisable with the Tera template engine, and commits can be filtered or grouped by regex, file path or tag.

It also pulls extra metadata from GitHub, GitLab, Gitea, Forgejo and Bitbucket, calculates semantic version bumps automatically, and can prepend new notes to an existing changelog. It runs on Linux, macOS and Windows, and slots into CI and automated release workflows. There is Jujutsu support too, plus Git submodule handling and JSON context export.

**For my projects:** Nothing for my projects, Changelog generation for my repos, and none of my projects has a release-notes step to automate.

**Spark (code-factory):** git-cliff could turn merged work-order commits into release notes for each repo.

## 17. 29 Useful Free and Open Source Git Storage and Security Tools - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/01/Git-Clients.jpg)
**Projects:**
- [SOPS](https://github.com/getsops/sops): Simple and flexible tool for managing secrets
- [git-secrets](https://github.com/awslabs/git-secrets): Prevents you from committing secrets and credentials into git repositories
- [git-cliff](https://github.com/orhun/git-cliff): A highly customizable Changelog Generator that follows Conventional Commit specifications ⛰️
- [git-repair](https://git-repair.branchable.com/): Git-repair
**Source:** https://www.linuxlinks.com/useful-free-open-source-git-storage-security/ · **Karakeep:** `iim107d1o1xk5xvt1yzukag5`

**In short:** A LinuxLinks roundup of 29 free Git storage and security tools, from SOPS and git-secrets to git-repair and git-cliff. SOPS is already in my stack; git-secrets is the one I would actually add.

**Key points:**
- Covers 29 tools: large file handling, repo repair, encryption, secret protection, changelog generation, commit message discipline, multi-repo management
- Includes SOPS, which is already used for encrypted secrets in the homelab Flux repo
- git-secrets prevents adding secrets into git repositories
- git-cliff generates highly customisable changelogs from Git history
- git-repair repairs various forms of damage to git repositories
- All free and open source, Linux-focused

**Details:** This is a LinuxLinks roundup of 29 free and open source tools that extend Git beyond version control, covering large file handling, repository repair, encryption, secret protection, changelog generation, commit message discipline, and multi-repo management. The list includes SOPS, which is already used for encrypted secrets in the homelab Flux repo, plus git-secrets for preventing accidental secret commits, git-cliff for changelog generation, git-repair for damaged repos, and tools like ghq, gita, and mani for managing collections of repositories.

It is a catalogue rather than a deep review, so there is no benchmarking or hands-on testing. The useful part is knowing what exists when a specific Git problem comes up. SOPS is the one already trusted; git-secrets is the one worth adding next, as a pre-commit hook on the Flux repo to catch plaintext secrets before they land in storage.

**For my projects:**
- homelab-2nd: add git-secrets as a pre-commit hook on the Flux repo to catch plaintext secrets before they land in storage

**Spark (code-factory):** git-cliff could turn the merge history into a changelog and post it to the Mattermost channel after each verified merge

## 18. Claude Rescue - AI-assisted Linux rescue distribution - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/04/Linux-Distributions.png)
**Project:** [claude-rescue.seryx.be/claude-rescue.seryx.be](https://claude-rescue.seryx.be)
**Source:** https://www.linuxlinks.com/claude-rescue-ai-assisted-linux-rescue-distribution/ · **Karakeep:** `ce17f4r3z6jcmh8c6pg7pxax`

**In short:** Claude Rescue is a Debian-based bootable USB that pairs conventional recovery tools with Claude Code to diagnose and repair non-booting Linux and Windows machines. I would say it is a clever idea, but the Anthropic dependency and root access make it a risky one.

**Key points:**
- Debian-based rescue distribution, runs from bootable USB
- Recovers both Linux and Windows installations
- Uses Anthropic's Claude Code with root privileges and unrestricted storage access
- Commands are logged, destructive ops need confirmation, boot backups can stay on the USB
- Needs an internet connection plus a Claude subscription or Anthropic API key
- x86_64 only, active, package management via APT

**Details:** The distro is built for the case where a machine no longer boots. You describe the symptoms in plain language and Claude investigates, while the first system survey runs without touching attached storage. It covers the usual rescue scenarios: damaged bootloaders, missing UEFI entries, dual-boot trouble, filesystem corruption and failing drives. The safeguards are sensible, with confirmation before destructive steps and a record of what ran. The catch is that Claude Code runs as root with full access to connected storage, and the data it examines may go to Anthropic's servers. So the caution in the article is fair. I read about it, I did not try it.

**For my projects:** Nothing for my projects, Linux machine recovery is not a job any of my projects has, and a bootable rescue OS does not land in the homelab service stack.

## 19. Turn an old Android phone into a home server, no root needed, by Open-source Projects
![](https://opengraph.githubassets.com/1/sudiptacmd/homedroid)
**Project:** [homedroid](https://github.com/sudiptacmd/homedroid)
**Source:** https://www.opensourceprojects.dev/post/homedroid · **Karakeep:** `krctpk5jjzumbjl8f4yorrqe`

**In short:** Homedroid is an APK that turns an old Android phone into a self-hosted server, Jellyfin, NAS, photo backup and all, with no root and no Termux, and it is still a 0.9.x beta so I would say it is worth a look for a spare phone but not for the homelab.

**Key points:**
- Single APK install, no root, no Termux, Android 9 or newer
- Features: Jellyfin, NAS over USB and microSD, photo backup, web app hosting, local AI, MQTT, home automation
- Community modules: Vaultwarden, Syncthing, aria2, Cloudflare solver for Prowlarr, Minecraft (Paper) in 0.9.8.2 beta
- Direct Share for encrypted browser-to-browser file transfers over LAN, Safari support for large files over trusted HTTPS in 0.9.8.2 beta
- GPL-3.0 licensed, screenshots use mock API data and emulator output rather than hardware benchmarks

**Details:** The whole pitch is the no-root constraint. Most Android server projects want you to flash something or install a terminal emulator, and Homedroid skips that, so the bar is just sideloading an APK. The maintainer looks responsive too, with real bug fixes for Android 11 and 12 server loops, 32-bit phones failing to install apps, USB drives missing in Files, and local AI crashing on Android 17, each linked to an issue number.

The module system is the pragmatic part. Rather than baking everything into the core app, recent releases added community modules for Vaultwarden, Syncthing, aria2 and a Cloudflare solver for Prowlarr, and 0.9.8.2 beta adds Minecraft (Paper). Direct Share is a neat workaround too: open the same LAN address in two browsers, pick a device, and send files directly, encrypted.

The honest caveat is in the README itself. The screenshots use mock API data and emulator output, not hardware benchmarks, so treat the visuals as a UI preview rather than a performance claim. It is still 0.9.x, so expect rough edges.

**For my projects:**
- homelab-2nd: run a spare Android phone as a cheap edge node for small models or photo backup next to the k3s cluster. Would fit if no Kubernetes path, no backup story and no metrics, so it would not land in the cluster without a fight.

## 20. Dario is at it again..., by Better Stack
![](https://i.ytimg.com/vi/ydzU2Wxr7bQ/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=ydzU2Wxr7bQ · **Karakeep:** `nan5po5xnj7nlgvgm9h1rgdx`

**In short:** Dario Amodei argues frontier labs should slow recursive self-improvement, but the essay reads like a mix of policy proposal and Anthropic marketing. I would say it is interesting for the politics, not for anything I would run.

**Key points:**
- Anthropic CEO Dario Amodei proposes a 60 to 90 day pause before a much stronger model can be used to make future models.
- Anthropic delayed its next pre-training run from November to January, at least six weeks.
- Anthropic moved dozens of technical staff to safety and security, with over 100 more planned.
- Anthropic says it fixed over 18,000 security issues in its internal systems.
- Critics call the proposal regulatory capture, while Anthropic says the rules target only labs at or near the frontier.

**Details:** The essay argues that government testers or licensed evaluators should check frontier models, and that a model could be blocked from training or release for being too capable before it is shown to be dangerous. Dario calls the pause a control rod against recursive self-improvement, where AI helps build the next AI. Anthropic says it already waits 14 days after a frontier training run before using that model for capability research, and that it has delayed the next big pre-training run by at least six weeks. It also says it has moved capability staff to safety and security, and built restricted clusters for sensitive model weights. The reaction was mostly negative, with open source and gaming figures calling it regulatory capture. The last essay came 10 days before Claude Opus 5.5 shipped, so the slowdown claim is hard to take at face value. So yeah, that's that.

**For my projects:** Nothing for my projects, Frontier-model safety policy is not software I could run, and no project of mine has a job that maps to it.

## 21. A Next.js and Tailwind starter with husky, lint-staged, and pre-built components, by Open-source Projects
![](https://opengraph.githubassets.com/1/theodorusclarence/ts-nextjs-tailwind-starter)
**Project:** [github.com](https://github.com/theodorusclarence/ts-nextjs-tailwind-starter)
**Source:** https://www.opensourceprojects.dev/post/ts-nextjs-tailwind-starter · **Karakeep:** `ap2jvgoi5i19u6pvppgewei1`

**In short:** A Next.js 16, React 19 and Tailwind 4 starter from Theodorus Clarence with Husky, lint-staged, conventional commits and components that follow your brand colour. I would say it is a solid reference if you want that stack, but I have no Next.js app to scaffold.

**Key points:**
- Next.js 16 with App Router, React 19, TypeScript, Tailwind CSS 4
- By Theodorus Clarence; usable as a GitHub template, via create-next-app, degit, or a Vercel deploy button
- ESLint with auto-sorted imports, Prettier, Husky and lint-staged on staged files, conventional commit lint
- Release Please changelogs, GitHub Actions on pull requests, automatic branch and issue autolink
- Pre-built components adapt to a primary colour set through CSS variables; expansion pack for extra libraries and configs
- pnpm is the recommended package manager so the Husky hooks work properly

**Details:** Next.js 16 with the App Router, React 19, TypeScript and Tailwind CSS 4, from Theodorus Clarence. The tooling is the point: ESLint with auto-sorted imports, Prettier, Husky and lint-staged on staged files, conventional commit lint, Release Please changelogs, GitHub Actions on pull requests, plus an automatic branch and issue autolink. The pre-built components adapt to a primary colour set through CSS variables, so changing one variable restyles them. There is an expansion pack for extra libraries and configs, plus sitemap generation and an Open Graph helper. You scaffold with pnpm create next-app -e or degit, then pnpm install and pnpm dev, with pnpm recommended so the hooks work. A pages-directory branch exists but is unmaintained. Initial feedback is that it does quite a good job for someone who already knows they want this stack, and it will not write the app for you. So yeah, that's that.

**For my projects:** Nothing for my projects, Next.js app scaffolding; none of my projects is a Next.js app that needs a starter template.

## 22. Open source Android music player, no data collection, still in beta, by Open-source Projects
![](https://opengraph.githubassets.com/1/realidkroo/mochy-music)
**Project:** [Mochy Music](https://github.com/realidkroo/mochy-music)
**Source:** https://www.opensourceprojects.dev/post/mochy-music · **Karakeep:** `t0ul7dj9nxl3mvok1vhscyvi`

**In short:** Mochy Music is an open-source Android player with no data collection, still in beta. I would say it's worth watching if you play your own files, but it is not a homelab fit.

**Key points:**
- Open-source Android music player, no data collection, no account required
- Runs on Android 8.0 and up
- Installed by side-loading an .apk from GitHub releases, arm64 or universal build
- Still in beta, bug reports requested
- Impersonator sites called out, official source is GitHub releases or mochy.fun

**Details:** So Mochy Music is a no-nonsense Android player for files you already own, and the whole pitch is that it does not phone home. Installation is the standard side-load dance: grab the .apk, pick arm64 if you are unsure, approve the install prompt. On first launch it asks for a username and walks you through importing your music.

It is honest about being unfinished, with a beta warning right up front and a request for bug reports. There is a roadmap on a Figma board, a wiki at mochy.fun and a Discord server. The author also warns about impersonator sites, which tells me they are paying attention to how the project gets represented.

I would say the fundamentals are right: open source, clear privacy stance, no telemetry. But it is a phone app, not something that slots into my setup, so it is a watch item rather than a install. This time I can call it a day.

**For my projects:** Nothing for my projects, an Android music player for files you already own has no counterpart in my projects, and a phone app is not something I run in the cluster.

## 23. Mount Amazon S3 buckets as a local file system for high read throughput, by Open-source Projects
![](https://opengraph.githubassets.com/1/awslabs/mountpoint-s3)
**Project:** [mountpoint-s3](https://github.com/awslabs/mountpoint-s3)
**Source:** https://www.opensourceprojects.dev/post/mountpoint-s3 · **Karakeep:** `t00k3vxbvdocqmasnxoh31o2`

**In short:** Mountpoint for Amazon S3 mounts a bucket as a local filesystem for read-heavy workloads, and it is honest about not being full POSIX. I would say it is worth a look only if S3 is already part of your storage.

**Key points:**
- Open-source project from AWS Labs
- Mounts an S3 bucket as a local file system
- Optimised for high read throughput on large objects
- Supports sequential writes of new objects from a single client
- Generally available, with a public roadmap
- Version 1.4.0 had intermittent read failures; upgrade to 1.4.1 or later

**Details:** So Mountpoint for Amazon S3 is a file client that turns an S3 bucket into something your applications can read with ordinary open and read calls. It translates those calls into S3 object API requests, which is handy when you want elastic storage without downloading everything first or rewriting code for the S3 API.

It is deliberately narrow. The README says not to use it for editing existing files, so no Git repositories and no running vim in a mounted bucket. Writes are sequential new objects from one client at a time, which follows how S3 actually works rather than pretending it is a normal disk.

Packages are available for Amazon Linux 2023, other RPM-based distributions, and Ubuntu, with separate Graviton builds. That is straightforward enough, but the caveat matters: version 1.4.0 had intermittent read failures, so you want 1.4.1 or later before trusting it.

**For my projects:** Nothing for my projects, nothing in my projects mounts an S3 bucket as a filesystem; durable storage is the OMV box and MinIO only holds Postgres backups, so there is no job for it to replace.

**Spark (homelab-2nd):** mount the MinIO backup bucket read-only with Mountpoint and run a restore drill without downloading the whole archive first

## 24. Self-hosted fitness tracking with Apple Watch and Wear OS apps, by Open-source Projects
![](https://opengraph.githubassets.com/1/codewithcj/sparkyfitness)
**Project:** [sparkyfitness](https://github.com/codewithcj/sparkyfitness), also [SparkyFitness](https://github.com/CodeWithCJ/SparkyFitness)
**Source:** https://www.opensourceprojects.dev/post/sparkyfitness · **Karakeep:** `g2hpm9ff4y61b1x5g3axrqbj`

**In short:** SparkyFitness is a self-hosted fitness tracker with Apple Watch and Wear OS companion apps, Home Assistant integration and OIDC auth, but it is source-available under a non-commercial licence, so it is not a straight swap for a commercial app.

**Key points:**
- Self-hosted platform: backend API plus storage, web frontend, native iOS and Android apps, Apple Watch and Wear OS companions
- Covers nutrition, exercise, hydration, sleep, fasting, mood and body measurements, with goals, charts and multi-user family access
- Authentication includes OIDC, TOTP, passkeys and MFA
- Home Assistant integration logs water, medication, brushing and weight from automations via an API key
- Source-available, non-commercial licence requiring permission for commercial use
- Repository at github.com/codewithcj/sparkyfitness

**Details:** SparkyFitness tries to pull nutrition, workouts, sleep, fasting and body measurements into one self-hosted app on your own hardware, with no third-party services in the loop. The watch companion apps are the part most self-hosted tools skip, covering goals, water, weight, fasting, medications, workouts and watch face complications. It also consolidates what would otherwise be three or four subscriptions per person, since the README puts one good nutrition app at $40 to $100 a year. The authentication story is serious for something holding health data, with OIDC, TOTP, passkeys and MFA rather than an afterthought. The main caveat is the licence: non-commercial and permission needed for commercial use, so read it before building on it. It is aimed at people who already self-host and are tired of fragmented health data, and it looks like a solid one to evaluate.

**For my projects:** Nothing for my projects, fitness and health tracking is a job none of my projects has, so it does not land anywhere.

## 25. Self-hosted WhatsApp CRM on the official Business API, MIT-licensed, by Open-source Projects
![](https://opengraph.githubassets.com/1/arnasdon/wacrm)
**Project:** [wacrm](https://github.com/arnasdon/wacrm)
**Source:** https://www.opensourceprojects.dev/post/wacrm · **Karakeep:** `c4g13q01jtvlglov2qwy80rt`

**In short:** wacrm is a MIT-licensed, self-hosted WhatsApp CRM built on the official Meta Cloud API with Next.js 16 and Supabase, and it's a solid forkable alternative to per-seat hosted tools, though it needs real ops comfort.

**Key points:**
- MIT-licensed, self-hosted, Next.js 16 with Supabase for Postgres and auth
- Uses Meta's official WhatsApp Cloud API, not unofficial workarounds
- Shared inbox, contacts with tags and custom fields, CSV import and deduplication
- Kanban sales pipelines, template broadcasts with delivery and read tracking
- No-code automation builder with triggers, branches, waits, tags and webhooks
- Bring-your-own OpenAI or Anthropic key for the AI reply assistant

**Details:** I read about this one rather than running it. wacrm is a full CRM for teams selling and supporting over WhatsApp, and the whole pitch is that your data stays in your own Supabase project with no per-seat fees and no plan tiers gating the API. That's a fair trade if you have some technical capacity, since you'll need to be comfortable with Supabase and deployment. The AI assistant takes your own key stored encrypted, with a per-conversation cap and a clean handoff to a human, and there's a knowledge base with hybrid retrieval using Postgres full-text search or pgvector. Team accounts are scoped with roles from the start, and solo use stays single-user with zero setup. The README is honest about what it isn't, with a comparison table against Kommo, Trengo, respond.io and WATI. I would say it's quite a good job for a small team that wants to own the stack, but a hosted tool is still the pragmatic call if you need vendor support and zero ops burden. Project ID: wacrm.

**For my projects:** Nothing for my projects, WhatsApp CRM is a customer inbox and sales pipeline job, and none of my projects has that line, so it does not land.

## 26. 用 Rust 和 GPUI 重写的 Windows 任务管理器，界面按刷新率流畅刷新, by Open-source Projects
![](https://www.opensourceprojects.dev/images/open-source-logo-830x460.jpg)
**Project:** [argus](https://github.com/ray-lea/argus), also [Argus](https://github.com/Ray-lea/Argus)
**Source:** https://www.opensourceprojects.dev/post/argus · **Karakeep:** `q2k6mb4m6sfcnyin6a58vah2`

**In short:** Argus is a Windows task manager rewritten in Rust with GPUI, refreshing its UI at the display refresh rate. I read about it, I did not run it, and it does not land in any of my projects.

**Key points:**
- Windows task manager, rewritten in Rust with GPUI
- UI refreshes fluently at the display refresh rate
- Source at github.com/ray-lea/argus (Ray-lea/Argus)
- Body of the article was not available, so details come from the title and links only

**Details:** The title is the whole story here: a Windows task manager, rebuilt in Rust with GPUI, drawing its interface at the refresh rate so it stays smooth. The candidate links point to Ray-lea/Argus on GitHub. I could not fetch the body, so I cannot say what metrics it shows, how it compares to the built-in manager, or what licence it ships under. It is a desktop system monitor for Windows, and nothing in my projects needs one of those.

**For my projects:** Nothing for my projects, a Windows desktop task manager, and no project in my list needs a system monitor.

## 27. HedgeDoc 1.x is maintenance-only while the 2.0 rewrite splits into backend and f..., by Open-source Projects
![](https://opengraph.githubassets.com/1/hedgedoc/hedgedoc)
**Project:** [hedgedoc](https://github.com/hedgedoc/hedgedoc)
**Source:** https://www.opensourceprojects.dev/post/hedgedoc · **Karakeep:** `mjdjc4bvkmag3wbkrdb2yfq7`

**In short:** HedgeDoc is a real-time collaborative markdown editor, and right now it is in an honest middle phase: 1.x is stable but frozen, 2.0 is a split backend and frontend rewrite that is not finished yet. I would say watch it, do not migrate to it.

**Key points:**
- Real-time collaborative markdown notes, AGPLv3 licence
- 1.x is maintenance-only: no feature requests, no PRs accepted, non-critical bugs may be closed
- 2.0 is a full rewrite split into backend and frontend, both in the same repo
- Main branch holds the 2.0 dev code, master branch holds 1.x
- Public alpha demo at hedgedoc.dev; docs may change
- Community on Matrix, plus forums and a release feed

**Details:** So HedgeDoc is the thing where several people edit the same markdown document at once, and the maintainers have admitted the old codebase got tangled enough that adding features became a slog. The pragmatic answer is a complete rewrite, with 1.x kept alive but frozen. That is a fair stance, and more honest than most projects manage.

The 2.0 work separates backend and frontend while keeping them in one repository, which keeps coordination simple and lets each side move on its own. There is a public alpha to poke at and docs for running it yourself, with the caveat that things may shift. If you run 1.x in production today you keep a stable tool but no new features; if you eye 2.0 you are signing up for something still taking shape. I would say that trade-off is stated plainly, which counts for something.

**For my projects:** Nothing for my projects, collaborative markdown notes: the homelab has no wiki or shared-notes service, only docs-mcp for indexed manuals and Opengist for gists.

## 28. One OpenAI-compatible endpoint for your API keys, subscriptions, and local model..., by Open-source Projects
![](https://opengraph.githubassets.com/1/mnfst/llm-gateway)
**Project:** [llm-gateway](https://github.com/mnfst/llm-gateway)
**Source:** https://www.opensourceprojects.dev/post/llm-gateway · **Karakeep:** `i0maixeiyy0xvwf70uts3qa0`

**In short:** Manifest LLM Gateway is an open-source router that puts one OpenAI-compatible endpoint in front of API keys, subscriptions and local models. I would say it is worth a look if you are juggling providers, but it is still plumbing.

**Key points:**
- Open-source LLM gateway by Manifest, routing API keys, subscriptions and local models through one OpenAI-compatible endpoint.
- Keeps full body logs for both successful and failed requests.
- Tracks spend down to the dollar, with limits and notifications.
- Falls back to another model when a query fails.
- Ships Docker image manifestdotbuild/manifest plus one-click deploys for Render, Railway, AWS and GCP.

**Details:** I read about Manifest LLM Gateway on opensourceprojects.dev. It sits between an app and model providers, so the app talks to one OpenAI-shaped endpoint instead of juggling SDKs. It logs full request and response bodies, including errors, tracks cost to the dollar with limits and alerts, and can retry on another model when one fails. Deploy options are Render, Railway, AWS, GCP and a Docker image. I have not run it. The pitch is provider independence, which I like, but it is still one more service to host and watch. Initial feedback in the article is that the plumbing looks well-considered.

**For my projects:**
- homelab-2nd: Run Manifest LLM Gateway alongside or in place of llm-hub as the model gateway, with one OpenAI-compatible endpoint, per-request body logs, dollar-level spend tracking and automatic fallback to another model.

## 29. Why SpaceX Wants a Million AI Datacenters in Orbit, by Better Stack
![](https://i.ytimg.com/vi/JjWi7-VkFl0/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/JjWi7-VkFl0 · **Karakeep:** `g9vmqxo4aylrvvmo7fl3d9td`

**In short:** SpaceX got approval to launch a million AI datacentres into orbit with Nvidia chips, which is a space venture rather than anything I could run. I would say it is fascinating and not worth planning around.

**Key points:**
- SpaceX partnered with Nvidia to supply the chips for the orbital datacentres
- The plan is around 90 times more satellites than Starlink has in orbit today
- Each satellite is about 75 metres wide with large solar panel arms
- Nvidia's flagship AI Rack was rebuilt to a third of its size and is due to launch in 2027
- Compute in orbit costs 2.5 to 3 times more than on the ground today, and about 1.5 times more in 10 years if launches get much cheaper

**Details:** The pitch is that power is the problem on Earth, while in the right orbit a satellite can stay in direct sunlight almost permanently with no grid or land needed. The catch is heat, because there is no air in space to carry it away, so the satellites need giant radiator panels to shed heat as infrared. Nvidia's part is a shrunken AI Rack built to fit on a rocket, and if a GPU dies up there nobody can go and fix it. So AI datacentres in space are coming, but the cost and maintenance story is still rough.

**For my projects:** Nothing for my projects, not software I can run, an orbital datacentre venture, so no line of my projects has that job.

## 30. Horilla CRM - customer relationship management software - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2019/03/crm-customer-relationship-management-business-sales-marketing-system-concept2.jpg)
**Project:** [Horilla CRM](https://github.com/horilla/horilla-crm)
**Source:** https://www.linuxlinks.com/horilla-crm-customer-relationship-management-software/ · **Karakeep:** `ockp8um8dihwrfbe5j4mcyep`

**In short:** Horilla CRM is an open source customer relationship management web app in Python, and I would say it is not worth it for my projects.

**Key points:**
- Horilla CRM is free and open source software under the GNU Lesser General Public License v2.1.
- It is written in Python and is part of the wider Horilla business management platform.
- Features include account profiles, contact management, leads, opportunities, sales forecasting, campaigns, dashboards and reports.
- It supports CSV and Excel export, role-based permissions, activity auditing and real-time WebSocket notifications.
- The website given is github.com/horilla/horilla-crm.

**Details:** This is a broad CRM package rather than a small tool. It covers the usual commercial side of things: companies and contacts, lead capture, pipeline stages, forecasting, marketing campaigns, calendar items and customer interaction timelines. It also has the enterprise bits, like granular permissions, auditing and global search. I read about it, I did not run it, so this is based on the feature list. The useful distinction is that it sits inside the Horilla business management platform alongside HR and ERP applications, so it is really aimed at organisations managing sales and customer work. For my own setup, that is too much process for too little gain.

**For my projects:** Nothing for my projects, customer relationship management and sales pipeline tracking is not a job any of my projects does, so a full CRM lands nowhere in the homelab.

## 31. Pencil - Haskell static site generator - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/10/SSG-4.png)
**Project:** [pencil](https://github.com/elben/pencil)
**Source:** https://www.linuxlinks.com/pencil-haskell-static-site-generator/ · **Karakeep:** `cg9xpnlb17xgwnnn7289skbb`

**In short:** Pencil is a Haskell library for building static sites and blogs, with Markdown via Pandoc, Sass processing and RSS feeds. I would say it is interesting if you already write Haskell, but it is a library you code against, not a generator you point at a folder, so it is a maybe rather than a swap for me.

**Key points:**
- Haskell library by Elben Shira, BSD 3-Clause licence
- Markdown rendering through Pandoc, Sass and SCSS to CSS
- Blogging helpers with chronology, tags, tag archives and RSS feeds
- Nested layouts, collections, YAML preambles and template partials
- Site structure and generation written explicitly in application code, not config files

**Details:** Pencil is a static site generator library rather than a finished tool. A site is defined by a Haskell program that says which files to load and how to combine them, with pages nested inside layouts and variables passed between components. It covers the usual ground: Markdown, stylesheets, reusable templates, conditionals and loops, collections, path manipulation, pass-through for assets and RSS feeds. The library is aimed at developers learning Haskell while still giving enough control for bigger sites. BSD 3-Clause, written in Haskell, with examples for simple sites, blogs and more complex structures.

**For my projects:**
- morning-brew: replace the marmite site generation with a Haskell program built on Pencil that renders the digest pages. Would fit if it is a library you code against, not a generator you point at a folder, so the whole site step would need rewriting.

## 32. Scoold - question and answer platform - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2018/06/Internet-Forum-Software.png)
**Project:** [scoold](https://github.com/Erudika/scoold)
**Source:** https://www.linuxlinks.com/scoold-question-answer-platform/ · **Karakeep:** `yqwo6lwohrgoxowkyiphxx7m`

**In short:** Scoold is a self-hosted, Stack Overflow-style question and answer platform from Erudika, Apache 2.0 licensed. It does the job, but it needs a separate Para backend, and that is more moving parts than I would take on for a knowledge base.

**Key points:**
- Q&A with voting, reputation scoring, badges and full-text search
- Uses Para as its backend over HTTP or HTTPS for storage and search
- Written in Java, developer Erudika, Apache License 2.0
- Community edition covers the core; a commercial edition adds more
- Spaces, LDAP and social auth, REST API, signed webhooks, backup and restore, mutual TLS

**Details:** Scoold is a Q&A platform for teams and communities rather than a chronological forum. You ask a question, people answer, and voting floats the useful ones to the top, with reputation and badges on top. It is Java and it separates the web app from the data layer, talking to Para over HTTP or HTTPS, which is what handles storage and search. That split means several Scoold instances can share one Para environment or run isolated.

The feature list is long and sensible: Markdown with code highlighting, spaces for separating groups, location filtering, email notifications, multilingual with right-to-left support, REST API with OpenAPI docs. It deploys on Linux and can use different databases through Para. The catch for me is that it is a two-service stack, app plus backend, and my cluster already has docs-mcp for indexing manuals. Adding a whole Q&A front end on top of that is a second system to keep alive.

**For my projects:**
- homelab-2nd: sit next to docs-mcp as a Q&A layer over the manuals. Would fit if a second backend (Para) to run and back up.

## 33. Kehrwoche - shared household organiser - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/07/003-chinese-food.png)
**Project:** [Kehrwoche](https://github.com/ChrissWalters/Kehrwoche)
**Source:** https://www.linuxlinks.com/kehrwoche-shared-household-organiser/ · **Karakeep:** `u5k62kj5wcutjhiq1jl6uka0`

**In short:** Kehrwoche is a self-hosted household organiser for chores, shopping and shared costs; I would say it looks fine for a shared flat, but it has no place in my stack.

**Key points:**
- Self-hosted app for coordinating everyday responsibilities among people living together.
- Automatic rotation of recurring chores, fixed assignments, deadlines, reminders, points and a leaderboard.
- Collaborative shopping lists with suggestions based on previous purchases.
- Shared expenditure recording with cost allocation, individual balances and settlement calculation.
- Mobile-first browser interface, SQLite or PostgreSQL, invite by join code, AGPLv3, written in Python and JavaScript.

**Details:** Kehrwoche is a free and open source self-hosted app for shared households, with rotating chores, fixed assignments, task deadlines, reminders, points, leaderboards, shopping lists, shared expenditure and settlements. It also has a communal noticeboard, notifications, avatars, admin roles and an OpenAPI interface. It is intended mainly for a private network or VPN, which fits its household focus. It looks complete for its job, but I do not run anything that manages chores or shared household spending, so there is no service for it to replace or sit next to.

**For my projects:** Nothing for my projects, household chore and shared-expense coordination, and nothing in my projects has that job.

## 34. Docker made a VM?? (Docker Sandboxes), by NetworkChuck
![](https://i.ytimg.com/vi/lOqIh3iZy6U/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=lOqIh3iZy6U · **Karakeep:** `p8ven6ukhuik3rb4l1f3738d`

**In short:** Docker now ships a micro VM tool called Docker Sandboxes that boots in 1.3 to 3 seconds with its own kernel, built to give coding agents like Claude Code their own isolated machine. It is free and sponsored content, and it is genuinely interesting for untrusted agent runs.

**Key points:**
- Micro VMs with their own kernel, file system, network and Docker engine, booting in 1.3 to 3 seconds versus 30 to 60 for a typical VM
- Runs on Mac (Apple Silicon), Ubuntu (KVM) and Windows (hypervisor platform)
- Launched with sbx run --name <name> claude ., sharing only the chosen project directory with the host
- Network policies: open, balanced (default deny with allow list) or locked down
- Bypass permissions is on by default; the sandbox is treated as the security boundary
- Sponsored by Docker; video by NetworkChuck

**Details:** The tool is Docker Sandboxes, installed as a CLI, and it creates a micro VM per agent run rather than a container. Each VM has its own kernel, its own file system and its own Docker engine, so an agent can spin up containers inside it without touching the host. Boot is fast because it skips firmware and bootloader, keeps only 13 virtual devices and runs one small program instead of dozens of services. The directory you pass in is the only thing shared between host and guest.

The honest framing is that this is for agents, not for you. Claude Code, Codex, Cursor and Hermes are named as targets, and the pitch is that the agent gets its own place. I would say it is a neat answer to running untrusted agent code, though the sponsored angle is worth keeping in mind. It does not replace a real VM for infrastructure work, and it is not a container.

**For my projects:**
- code-factory: run each Builder stage inside a Docker Sandbox micro VM so untrusted agent code never touches the host. Would fit if no wiring into the Paperclip board or the factory stages yet.

**Spark (code-factory):** Factory Canary could prove each stage agent boots its own Docker Sandbox micro VM before running code

## 35. Train Your Own LLM From Scratch for 45 Cents, by Better Stack
![](https://i.ytimg.com/vi/jpu9pN4pYGM/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/jpu9pN4pYGM · **Karakeep:** `l7zavm7tax5vk6f9yojk1bpz`

**In short:** Minimind is an open source repo that trains a 64 million parameter model from scratch in two short Python steps for about 45 cents, and it is more of a teaching demo than a model I would actually run.

**Key points:**
- Open source project called Minimind, linked from the video description
- Trains a model with 64 million parameters, against GPT-3's 175 billion
- Two steps: next-token prediction over 1.2 GB of text, then chat fine-tuning on example conversations
- Loss starts around 8.9 and drops below 5 within a thousand steps
- About two hours for step one and about one hour for step two on one rented GPU
- Total cost of 45 cents, per the title

**Details:** So the whole thing is a small script you can watch learn in real time, and that is genuinely the appeal: you see the text get tokenised, the model score every possible next token, and the weights nudge towards the right answer across the training log. It is next-token prediction and chat tuning, just at a size you can actually follow.

I would say it is a nice way to see how a model is built, but it is not a model I would ship. Sixty four million parameters is tiny, and nothing in the video suggests it beats a small off-the-shelf model on real tasks.

**For my projects:**
- homelab-2nd: run the trained 64M model behind llm-hub as an extra tiny backend for the cheaper-small-model gap. Would fit if nothing in the source shows it beats a small off-the-shelf model on real tasks.

## 36. Neiliro - self-hosted household management - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/07/046-food.png)
**Project:** [neiliro](https://github.com/neiliro/neiliro)
**Source:** https://www.linuxlinks.com/neiliro-self-hosted-household-management/ · **Karakeep:** `rda0dabeviejwv5uotjeo5b5`

**In short:** Neiliro is a self-hosted household management app with a strong finance focus and browser-side encryption of text. It looks complete on paper, but I do not have a household-management line in my projects for it to replace.

**Key points:**
- Integrated app for tasks, notes, calendars, shopping lists, mailbox, accounts, budgets and receipts
- Each household stored in one SQLite database
- Textual content encrypted in the browser with a family key not held by the server
- Dates and monetary amounts stay readable by the server for calculations
- PWA with read-only offline access, AGPLv3, written in TypeScript
- Developer is Neiliro, website github.com/neiliro/neiliro

**Details:** Neiliro tries to be the one place for domestic affairs instead of stitching together separate productivity tools. It has Kanban tasks, linked notes, shared calendars, shopping lists, a shared mailbox that can become tasks, financial accounts, budgets, recurring transactions and receipt management. The privacy model is a split one: private notes, tasks and attachments are encrypted in the browser, while structured dates and amounts remain visible to the server for finance and recurring events. That distinction matters if I were trusting it with household data. It is AGPLv3 and TypeScript, so the source is open and it could be self-hosted, but it is not a tool any part of my stack currently needs.

**For my projects:** Nothing for my projects, household management has no service in my stack to replace or extend, and nothing in my projects runs tasks, notes, calendars, shopping lists or household finances together.
