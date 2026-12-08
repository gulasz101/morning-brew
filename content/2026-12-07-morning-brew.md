---
date: 2026-12-07
slug: 2026-12-07-morning-brew
tags: PHP, Software Rewrite, Taylor Otwell, Laravel, Rust, Raspberry Pi, Suspend To RAM, Raspberry Pi 5, Power Management, Backup Software, Data Replication, ZFS, Zrepl, Snapshot Management
---

Morning Brew for 2026-12-07: 35 items written from 38 hoarded bookmarks and feeds, 3 dropped after a failed retry.

### RSS

## 1. PHP’s biggest defender just rebuilt his life’s work in Rust..., by Fireship
![](https://i.ytimg.com/vi/ICptdNWO4S0/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=ICptdNWO4S0 · **Karakeep:** `k19cidioedpj4t67lbdgxgy1`

**In short:** Fireship covers Taylor Otwell's new Laravel Rust framework, a from-scratch rewrite on Axum and Tokio that claims 18x the throughput of Laravel PHP, plus the broader trend of tooling moving to Rust. It is a hype video with real numbers, and I would say the 18x figure matters less than the 62ms versus 78ms latency at normal traffic.

**Key points:**
- Taylor Otwell released Laravel Rust, a new framework on Axum and Tokio compiling to a single binary, built in two months with cloud agents.
- Benchmarks: Rust 1,774 req/s versus PHP 97 req/s; Laravel Go also 10x'd PHP.
- At 50 req/s median latency was 62ms versus 78ms; PHP burned 52% more CPU.
- Cold builds take about 3 minutes in Rust versus 27 seconds in PHP.
- No composer packages, Blade or LiveWire carry over; compiler enforces types, form permissions and bound SQL params.
- Sponsored by CodeRabbit; curl's AI Rust rewrite turned 185,000 lines of C into 340,000 lines of Rust.

**Details:** So the headline is that Laravel Rust is not PHP calling Rust through an FFI, it is an entirely separate framework, and none of your existing packages come along. The 18x traffic claim comes from seven benchmarks serving the same tiny API with 200 posts for 10 authors. At the peak Rust did 1,774 requests per second against PHP's 97, and even Laravel Go managed 10x. But at a normal 50 requests per second the median latency was 62 milliseconds versus 78, so the typical end user would not notice. What could change is the cloud bill, since PHP burned 52% more CPU, though PHP was running on FrankenPHP, a Go app server, so it lost while being carried by a compiled language. Cold builds are the other cost: about three minutes in Rust against 27 seconds in PHP. The rest of the video tours the wider Rust migration, UV and Ruff in Python, VET and Rolldown in JavaScript, TurboPack in Next.js, Tailwind v4, and Bun spending 165,000 dollars in tokens to move from Zig to Rust for a 2% gain. It also admits Rust is not always right, with Microsoft porting the TypeScript compiler to Go and Prisma moving its query engine back to TypeScript. Verdict: the numbers are real but the framing is hype, and the latency gap at normal load is small.

**For my projects:** Nothing for my projects, A web framework is not a stage in my factory and nothing I run needs a Rust backend rewrite.

## 2. You can FINALLY put your Raspberry Pi to sleep!, by Jeff Geerling
![](https://i.ytimg.com/vi/Aes0EE5R8S0/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=Aes0EE5R8S0 · **Karakeep:** `ua31rh82sd7p2fp3lz7qp3hj`

**In short:** Raspberry Pi 5 finally gets suspend to RAM in beta, dropping to 150 mW, but only through a power button or GPIO trigger since USB and Ethernet go dark.

**Key points:**
- Covers Pi 5, Pi 500, Pi 500 Plus and Compute Module 5, all BCM2712 boards
- 150 mW in suspend, versus 2.3 W idle and 1.3 W shutdown at defaults
- Beta feature, enabled via raspi-config beta access and apt upgrade
- USB and Ethernet are off during suspend, so no wake on LAN and no spacebar wake
- Wake via the power button, GPIO pins, or the built-in RTC after a set time

**Details:** Jeff Geerling walks through the new suspend to RAM support announced for the Pi 5 family. The power draw lands at 150 milliwatts, which is even lower than shutdown at default settings, so a solar time lapse rig could sleep between shots. The catch is that USB and Ethernet both go down, so waking has to happen at the board itself, and Wake on LAN is out unless you hack around it. YouTube playback survives a suspend and resume cycle, which is a good sign. It is still beta, with a forum post for feedback, so expect rough edges.

**For my projects:** Nothing for my projects, hardware power management for Raspberry Pi boards, and nothing in my projects runs on a Raspberry Pi.

## 3. zrepl - ZFS backup and replication - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/01/Backup-software.png)
**Project:** [zrepl](https://github.com/zrepl/zrepl)
**Source:** https://www.linuxlinks.com/zrepl-zfs-backup-replication/ · **Karakeep:** `zqsrmaolf8duhagd9v9uzw6v`

**In short:** zrepl is a Go tool that does snapshot management, incremental replication and retention for ZFS filesystems in one service. It looks solid, but my homelab has no ZFS layer for it to act on.

**Key points:**
- Backup and replication tool for ZFS filesystems, written in Go and MIT licensed.
- Combines snapshots, incremental transfers and retention policies in one background service.
- Push and pull replication over SSH, TCP and TLS with client authentication.
- Handles encrypted dataset replication, compressed streams, bandwidth limits and Prometheus metrics.
- Developed by Christian Schwarz and contributors.
- Website is the GitHub repo at github.com/zrepl/zrepl.

**Details:** So zrepl is the kind of tool that replaces a pile of separate snapshot and replication scripts with one job-based service. It manages ZFS holds and bookmarks to keep incremental sync working, resumes interrupted streams, retries temporary network failures, and prunes old snapshots with progressively less frequent recovery points. There are pre and post snapshot hooks too, including MySQL and PostgreSQL integration. I would say it is quite good job for anyone running ZFS, but the catch for me is simple: durable storage here is the OMV box, and nothing in the projects is described as ZFS. Without that layer, zrepl has nothing to replicate.

**For my projects:** Nothing for my projects, ZFS backup and replication has no ZFS filesystem or dataset in the homelab to replicate.

## 4. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/mozilla-firefox-163-is-now-available-for-public-beta-testing-heres-what-to-expect · **Karakeep:** `eyfw48fatonvw9a8epbu5tg4`

**In short:** Mozilla has put Firefox 163 into public beta, with the final release expected on 12 January 2027. It is a browser release, so there is no real hook into my projects.

**Key points:**
- Public beta is available now, with the final release expected on 12 January 2027.
- Adds an "Open in Mini Window" option from a link's right-click menu.
- Runs third-party security modules in a separate process.
- Adds a setting to ask before closing multiple tabs in private windows.
- Includes Android and macOS changes, plus developer features like ident() and IntersectionObserver delay options.

**Details:** I read that Firefox 163 is now in public beta and should ship on 12 January 2027 as the first Firefox release of 2027. The headline changes are small but practical: opening links in a Mini Window, running third-party security modules in their own process, and a new prompt before closing several tabs in a private window. It also improves container labels in history, Alt plus scroll behaviour, iframe reloading, and sync by data type. There are platform-specific fixes for Android and macOS, including an OLED-friendly Darkest theme and native touch input on touchscreen MacBooks. Web developers get changes such as ident(), IntersectionObserver delay options, and a backdrop-filter blur fix. Mozilla also says not to use the beta for production work.

**For my projects:** Nothing for my projects, it is a browser release, and none of my projects has a browser component to replace or extend.

## 5. 12 Best Free and Open Source Desktop Personal Finance Tools - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/05/counts-coins-piggy-bank-with-dollar-bill-table.jpg)
**Source:** https://www.linuxlinks.com/best-free-open-source-personal-finance-software/ · **Karakeep:** `yzeptza8ixbt2g79v46u5ley`

**In short:** A LinuxLinks roundup of twelve free and open source desktop personal finance tools for Linux, from GnuCash and HomeBank through KMyMoney, Skrooge and Money Manager Ex. None of them touch anything in my projects, so this one is reading for its own sake.

**Key points:**
- Twelve tools listed: GnuCash, HomeBank, Money Manager Ex, KMyMoney, Skrooge, Grisbi, Eqonomize!, jGnash, BG Finanças, Kapytal, MOKKA Budget and GBP
- Desktop software only, all free and open source, all aimed at Linux
- GnuCash covers personal and small-business accounting, HomeBank manages home accounts
- MOKKA Budget and GBP focus specifically on household budgeting
- Commenters note Linux personal finance is somewhat lightweight, with Quicken-style direct ledger entry being a recurring wish

**Details:** LinuxLinks rounded up twelve desktop personal finance tools, each with its own portal page, full description, screenshot and links to resources. The list covers the familiar names: GnuCash for personal and small-business accounting, HomeBank for home accounts, Money Manager Ex as cross-platform easy-to-use software, KMyMoney for KDE, Skrooge, Grisbi, Eqonomize! for small household economies, jGnash, BG Finanças as a JavaFX manager, Kapytal for income, expenses, investments and household finances, MOKKA Budget and GBP as graphical budget planners.

The comments are as interesting as the list itself. One reader wishes Quicken were ported to Linux, another refuses to put financial information online, and Nota Bene argues Linux is lightweight in finance apps and developers should focus there instead of yet another music player. I would say the roundup is useful if you are choosing a desktop finance app on Linux, but it is a catalogue, not a recommendation with depth.

**For my projects:** Nothing for my projects, desktop personal finance bookkeeping; nothing in my projects handles accounts or budgeting, so there is no service to replace or extend.

**Projects:**
- [GnuCash](https://github.com/Gnucash/gnucash): GnuCash Double-Entry Accounting Program. Contribute to Gnucash/gnucash development by creating an account on GitHub.
- [HomeBank](https://www.gethomebank.org/en/index.php): A free personal financial-accounting software, licensed under GNU/GPL and available for Linux, Windows, Mac OS X.
- [Money Manager Ex](https://moneymanagerex.org/): Open-source, cross-platform, software that helps you organize your finances and keep track of where, when and to who the money goes. It is also a great tool to get a bird.
- [KMyMoney](https://kmymoney.org/): KMyMoney: The best Personal Finance Manager for free users.
- [Skrooge](https://skrooge.org/): Skrooge allows you to manage your personal finances, powered by KDE. Thanks to its many features, it is one of the most powerful way to enter, follow, and analyze your expenses.
- [Grisbi](https://sourceforge.net/projects/grisbi/): Download Grisbi for free. Grisbi is a very functional personal financial management program with a reasonable set of homefinance features.
- [Eqonomize!](https://eqonomize.github.io/): Eqonomize! - easy and efficient bookkeeping.
- [jGnash](https://github.com/ccavanaugh/jgnash): JGnash Personal Finance. Contribute to ccavanaugh/jgnash development by creating an account on GitHub.
- [BG Finanças](https://github.com/badernageral/bgfinancas): Personal Finance Manager / Gerenciador de Finanças Pessoais (JavaFX) - badernageral/bgfinancas.
- [Kapytal](https://github.com/JakubFranek/Kapytal): Kapytal is a PyQt-based Windows tool for managing personal or household finances. - JakubFranek/Kapytal.
- [MOKKA Budget](https://github.com/tpoerschke/mokka-budget): Monitoring, Organisierung, Kontrolle, Kategorisierung &amp; Analyse – Das Haushaltsbuch für volle Finanzkontrolle! - tpoerschke/mokka-budget.
- [GBP](https://github.com/redmoon1945/gbp): Designed and coded by &amp;quot;real&amp;quot; humans (assisted by AI for testing and code debugging), graphical-budget-planner is a free and open source application that facilitates the management….

## 6. webrarian - publish interactive R workspaces - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/10/SSG-4.png)
**Project:** [webrarian](https://github.com/coatless-wasm/webrarian)
**Source:** https://www.linuxlinks.com/webrarian-publish-interactive-r-workspaces/ · **Karakeep:** `d7ug9scqrmjzkwg6hv2rr4ie`

**In short:** webrarian turns collections of R scripts, datasets and packages into interactive websites where visitors run R directly in the browser through WebAssembly. I would say it is clever for teaching and reproducible demos, but it is not something I would run.

**Key points:**
- Runs R in the browser via the webR WebAssembly engine, so no R install or application server is needed
- Generated site is static and can be hosted on ordinary static hosting such as GitHub Pages or Netlify
- Includes a code editor, console, file browser, plots and environment info, with light and dark themes
- Supports file upload, rename, download and delete inside the browser workspace, plus shareable links
- The collection_mirror() function builds a self-contained webR mirror for offline use
- Written in R, licensed GNU Affero General Public License v3.0, by James Balamuta

**Details:** I read about this one rather than trying it. webrarian is an R package that packages up scripts, data and package dependencies into a browser-accessible workspace, and the whole thing runs as a static site. That is a neat trick for teaching materials or reproducible research demos, since a visitor can poke at the code and see the results without installing anything. Site authors configure resources through a _webrarian.yml file, and there are helpers for adding files and packages, previewing locally and publishing.

The downside for me is that none of my projects touch R publishing or interactive R workspaces. It is a developer and teaching tool, and I have no line in my stack where it would replace or sit next to something I already run. So yeah, interesting idea, not one I will pick up.

**For my projects:** Nothing for my projects, publishing interactive R workspaces; none of my projects runs R or has a line where an R workspace would sit.

## 7. Xerte Online Toolkits - e-learning authoring platform - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/04/038-online-learning.png)
**Project:** [xerteonlinetoolkits](https://github.com/thexerteproject/xerteonlinetoolkits)
**Source:** https://www.linuxlinks.com/xerte-online-toolkits-e-learning-authoring-platform/ · **Karakeep:** `etljdkrzp9q3m5oismmohuyr`

**In short:** Xerte Online Toolkits is a free, open source e-learning authoring platform from the University of Nottingham, and it is not something I would run.

**Key points:**
- Web-based authoring environment for interactive educational resources, template-driven, no programming needed
- Over 70 predefined page templates, multiple-choice, gap-fill, matching and model-answer assessments
- Multimedia, accessibility, keyboard navigation, screen reader support, high-contrast themes
- SCORM 1.2 and 2004 export, xAPI, LTI integration with learning management systems
- Apache License 2.0, written in JavaScript and PHP, optional AI-assisted content generation

**Details:** Xerte Online Toolkits lets teachers and instructional designers assemble learning objects by picking page types and configuring interactive elements. Resources range from short exercises to full modules, and they export as SCORM or xAPI for a VLE. There is accessibility support, collaborative authoring, adaptive content based on learner performance, and a Bootstrap template for responsive sites. I read about it, I did not run it. It looks like a solid tool for a school or a university, but my projects have no classroom, no course and no learner to track, so there is nowhere for it to land.

**For my projects:** Nothing for my projects, an e-learning authoring platform for classrooms and courses, and none of my projects has a learner to track.

## 8. Asus ExpertCenter Pro ET900N G3 - Nvidia DGX Powerhouse, by Level1Techs
![](https://i.ytimg.com/vi/TmyMIIs46z0/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=TmyMIIs46z0 · **Karakeep:** `x8ggu39ouvcle4rz9xkvrrqk`

**In short:** Asus's desktop implementation of Nvidia's GB300 DGX Station: 748 GB unified memory, dual 400 Gb NICs, 1600 W, built for training and fine-tuning rather than inference. It is a piece of hardware that costs more than a house, so it is not something I would put in my homelab.

**Key points:**
- GB300 Grace Blackwell 300 with 748 GB of unified memory (HBM plus LPDDR5) for running very large models
- Dual 400 Gb NICs, linkable to a second station; two stations cut training time roughly in half
- 1600 W power supply on a 15-amp outlet, liquid and air cooled, 110 V or 220-240 V
- Asus' implementation of Nvidia's DGX Station, on loan to Level1Techs for training and fine-tuning work
- Used for full-model fine-tuning of a Qwen 3.8 27B base, with the result heading to Hugging Face for 10-24 GB GPUs

**Details:** The reviewer frames this as a watershed moment and a piece of history, but also admits it costs more than his mum's house. The machine is aimed at businesses, labs and universities that need AI at the edge where cloud tokens do not make sense, and he is clear that it is really about training and fine-tuning rather than local inference. He and Patrick describe fine-tuning Qwen 3.8 27B with full model tuning inside an Nvidia NeMo container using Megatron core, and they note that offloading master weights and the optimiser to system memory lets them train models far larger than the GPU memory alone would allow. Benchmarks are on the Level1 forums, and a model is promised on Hugging Face.

**For my projects:** Nothing for my projects, It is hardware, not a service or tool, so nothing in my projects would replace, sit next to or extend it.

## 9. Distinguished Engineer., by Kai Lentit
![](https://i.ytimg.com/vi/AO3a6whrdG0/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=AO3a6whrdG0 · **Karakeep:** `pswxabvzqx162fzocytiscgh`

**In short:** A comedy sketch about enterprise sales where a distinguished engineer saves a deal by knowing the client's billing system better than they do. Funny, but it is not a tool, so there is nothing to run.

**Key points:**
- Short video sketch, source Kai Lentit on YouTube
- Characters include a sales rep, a skeptical client, and Alan Mercer, a distinguished engineer
- Alan claims authorship of the client's billing bridge, version 0.9, and lists old RFC and Java credentials
- Plot: ingestion layer keeps the old bridge alive, replays historical invoices into a new ledger, runs both in parallel, then migrates with rollback
- Sponsored by JetBrains, ends on a joke about not knowing what TCP is
- No code, product or licence is offered

**Details:** So this is a sketch about a sales call that goes nowhere until someone wheels out the distinguished engineer. The client is mid-contract for another thirteen months and refuses to migrate, because if it fails they get fired. Alan Mercer walks in with a resume that reads like a standards body, says he wrote their billing bridge at Christmas 2004, and points out that their settlement events do not arrive in order and sometimes arrive twice. The fix he proposes is sensible enough: an ingestion layer, keep the old bridge alive, replay invoices into a new ledger, compare totals, run in parallel, then migrate with a rollback path. Thirteen sprints, stable by Christmas. Then the punchline lands: Alan is off on a paid sabbatical next month, so the client gets a junior. I would say the sketch is quite good at mocking how enterprise sales actually works, the distinguished engineer as a closing tool, the deck, the alignment meeting, the legal sign-off. Nothing here is software I could run, though, so it stays a laugh and not a project.

**For my projects:** Nothing for my projects, it is a comedy sketch with no software, product or licence offered, so there is no job in my projects it could do.

## 10. bzfs - parallel ZFS replication and backup - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/01/Backup-software.png)
**Project:** [bzfs](https://github.com/whoschek/bzfs)
**Source:** https://www.linuxlinks.com/bzfs-parallel-zfs-replication-backup/ · **Karakeep:** `ah9r9giwpsohfh9gdctbei70`

**In short:** bzfs is a Python CLI for replicating ZFS datasets and managing snapshots; I would say it is not worth it for me because nothing I run is described as ZFS.

**Key points:**
- Command-line utility for replicating ZFS datasets and managing filesystem snapshots
- Written in Python and licensed under Apache License 2.0
- Developed by Wolfgang Hoschek, with source at github.com/whoschek/bzfs
- Runs on Linux and FreeBSD
- Supports concurrent replication, local push, pull and third-party-mediated modes, direct SSH transfers, retries and resumption
- Includes atomic snapshot creation, independent retention policies, inclusion and exclusion filters, dry-run mode and a companion job runner

**Details:** bzfs uses native ZFS send and receive operations. During initial replication it transfers the selected dataset and its snapshots, then later transfers only changes relative to a common snapshot. By default it does not modify the source or delete existing destination data, while administrators can explicitly enable extra operations for retention, reconciliation and reclaiming space. It also caches snapshot metadata and can work with snapshots created by other ZFS management utilities. The feature list is broad, but the match for my setup is weak because the described storage is an OMV box, not a ZFS replication target.

**For my projects:** Nothing for my projects, ZFS dataset replication and snapshot backup, and nothing I run is described as ZFS.

## 11. Learn How to Make Your Posts Go Further on Threads, by Meta Newsroom
![](https://about.fb.com/wp-content/uploads/2026/12/Threads-Ranking_Header.jpg?w=1200)
**Source:** https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/ · **Karakeep:** `ztqtqm1f4rjyrncx90m7zb1l`

**In short:** Meta explains how Threads ranks and recommends posts, with tips on replies and communities. It's a publishing guide, not a tool, so there's nothing to run here.

**Key points:**
- From Meta Newsroom, dated 7 December 2026
- A post always appears on your profile and may also show in followers' and non-followers' feeds
- Replies are treated as posts in their own right and can be recommended to people who don't follow you or the original author
- Posting in a relevant community can help people already talking about a topic find your post
- Early performance of a post affects whether it gets recommended more widely
- Significant signals include likes, shares, replies, saves, prior interaction with an author, and post topic, format and engagement

**Details:** Meta published an overview of how Threads recommends posts, aimed at creators who want their posts to reach more people. The feed is personalised: there's no single ordered list everyone sees, and a post has to match what a given reader is interested in. The system starts from thousands of candidate posts and narrows down using signals like who someone follows, topics they've shown interest in, and similar recent posts, then predicts actions like liking, replying, saving, sharing, following, time spent or scrolling past. Negative predictions matter too: if someone is likely to skip, hide or mute, the post is less likely to appear. People also shape their own feeds with 'Interested' and 'Not interested' controls. Useful to read if you post on Threads, but it's guidance, not software.

**For my projects:** Nothing for my projects, it's a publishing guide about Threads post ranking, not software I could run, and nothing in my projects has a Threads publishing job.

## 12. 🚨🚨 RawDawgin TypeScript 🚨🚨, by The PrimeTime
![](https://i.ytimg.com/vi/Ophp_qnrDHE/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=Ophp_qnrDHE · **Karakeep:** `wspycqmajmu7y4z6x6m52xto`

**In short:** It is a PrimeTime video about RawDawgin TypeScript, and the body was not available, so I cannot judge much beyond the title. I would say it is not worth a verdict from me.

**Key points:**
- Source: The PrimeTime YouTube video
- Title: RawDawgin TypeScript
- No transcript or description could be fetched
- No version, price or licence details are available

**Details:** The source text did not come through, so I only have the title to go on. It looks like a video about TypeScript from The PrimeTime, but I cannot tell what RawDawgin is, whether it is a tool, a joke or a tutorial, or who is behind it. That is a bummer because the title gives no numbers, versions or links to check. I would not call it useful without the body. I can only note the video exists and leave it at that. So yeah, that's that.

**For my projects:** Nothing for my projects, It is a video with no runnable tool behind it, so no service or stage in my projects replaces or extends it.

## 13. How To Write A Good Bug Report, by Brodie Robertson
![](https://i.ytimg.com/vi/ErEryfzpCAc/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=ErEryfzpCAc · **Karakeep:** `f8ucudkty73fhbxiaam9vdaa`

**In short:** A video on writing good bug reports. I could not fetch the body, so I am judging it from the title and the source name alone.

**Key points:**
- Source: Brodie Robertson
- Format: YouTube video
- Title: How To Write A Good Bug Report
- Body text was not available
- No candidate links were supplied

**Details:** This is Brodie Robertson talking about how to write a good bug report, and that is all I can say from what I have here. The body was not available, so there are no steps, examples or tools to judge. My read is that the useful part would be the checklist: what to include, what to leave out, and how to make a maintainer actually reproduce the issue. That is worth something, but it is advice, not software. I would say it is a reference to skim, not a thing to build around.

**For my projects:** Nothing for my projects, It is advice about bug reports, not software I could run, and no project has a bug-report intake job.

## 14. Qwen 4 35B Runs on a 16GB Mac Mini. It Shouldn’t, by Kai
![](https://i.ytimg.com/vi/QFWxR4Hcczc/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=QFWxR4Hcczc · **Karakeep:** `a216918wy05zmpq9dogmk86f`

**In short:** Qwen 4 35B runs at about 32 tokens a second on a 16GB Mac Mini because most of the 23.4GB file never touches the memory pipe. I would say it is impressive for private local chat, but not a reason to buy the base Mac Mini.

**Key points:**
- The file is 23.4GB, but only about 10.6GB of the model core needs to sit on the graphics side.
- It uses a mixture of experts with 256 experts per layer and about 3.8 billion active parameters per token.
- The n-gram table is 11.5GB of the file and can live on SSD, with about 18KB touched per token.
- Measured speed is about 32 tokens a second, dropping to 29.2 at 16,000 tokens of context.
- Recommended setup uses the IQ2 file from Unsloth, current llama.cpp source, a 16K context, and only one model loaded at a time.

**Details:** The article argues that file size against total RAM is the wrong ruler for this model. The download looks impossible because it includes a 20 billion parameter n-gram table, but that table is a lookup that only needs 16 rows per token, so it can stay on SSD. The real work comes from the mixture-of-experts core, where only a small part of the 35 billion parameters is active for each token. The KV cache is also much cheaper than a dense model, so long conversations lose only about 9% of speed at 16,000 tokens. The practical caveats matter: the model needs roughly 10.6GB on the graphics side, macOS does not expose all 16GB to the chip, and a second model loading can fail immediately. It is good for local chat, summaries and private documents under 16,000 tokens, but buying the 16GB Mac Mini just to save API money does not hold up.

**For my projects:**
- homelab-2nd: add Qwen 4 35B as a backend behind llm-hub for private chat, summaries and documents under 16,000 tokens. Would fit if it runs on a Mac, not in the k3s cluster, and only one model can be loaded at a time, so it has no Kubernetes path or metrics.

## 15. ImPlay - cross-platform desktop media player - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2021/07/3d-render-3d-illustration-minimal-style-video-player-media-with-play-button-white-background-video-playback-concept.jpg)
**Project:** [ImPlay](https://github.com/tsl0922/ImPlay)
**Source:** https://www.linuxlinks.com/implay-cross-platform-desktop-media-player/ · **Karakeep:** `a32p9r2g4zsxxkmap38mpqdq`

**In short:** ImPlay is an open mpv front-end with a Dear ImGui interface from tsl0922, GPL v2. Looks neat, but I have no media player slot in my setup, so no fit.

**Key points:**
- Built on mpv and Dear ImGui, written in C++, licensed GPL v2
- Cross-platform support for Linux, macOS and Windows
- Searchable command palette, quick settings panel, playlist and chapter management
- Hardware-accelerated decoding, audio and video equalisation, screenshot capture
- Opens media files, directories, DVDs, Blu-ray discs and ISO images
- Keeps mpv config files, Lua and JavaScript scripts and keyboard shortcuts

**Details:** ImPlay is a desktop multimedia player built on top of mpv and Dear ImGui, aiming to keep mpv compatibility rather than impose a different playback model. The interface adds a context menu, a searchable command palette and a quick settings panel covering playlist and chapter management plus audio, video and subtitle settings. It also handles optical media, ISO images and still images, and keeps the mpv power-user tools like config files, keyboard shortcuts, command-line arguments and Lua and JavaScript scripts. There is an interactive console with completion and history, an internal property inspector and a filterable log viewer. It is free and open source under GPL v2, developed by tsl0922. I read about it, I did not try it, and my verdict is that it is quite a good job for an mpv front-end, but nothing in my projects plays media locally, so it does not land.

**For my projects:** Nothing for my projects, no service in my homelab plays media locally, and ImPlay is a desktop player rather than something I would run in the cluster.

## 16. Show Claude Code a Bug Instead of Explaining It #claude #bug #programming, by Better Stack
![](https://i.ytimg.com/vi/syIVgNNrVwY/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/syIVgNNrVwY · **Karakeep:** `vl6gswyk5oyjv8olnueopnl2`

**In short:** Clippy is a Mac app that records bug videos and picks the key frames from your clicks and pointer stops instead of dumping thousands of frames on Claude, and local mode is free. I would say it's a neat trick for Claude Code users, but it's not something I'd run.

**Key points:**
- Clippy is a Mac app for recording bug videos for Claude Code.
- It saves clicks, pointer stops and highlights as key moments rather than raw pixels.
- Gemini samples video at about one frame per second, roughly 100 tokens per second.
- A 10 minute video is a lot of tokens, and most frames are just the mouse moving.
- Local mode is free.
- The source is a YouTube short from Better Stack.

**Details:** So the whole point here is token economy. Feeding a video to a model naively means sampling a frame every second, and that's around 100 tokens per second, so a 10 minute clip is huge and most of it is just the cursor moving around. Clippy's answer is to record where you clicked, where the pointer stopped and what you highlighted, and use those as the key moments. A bug video where you click the thing that breaks is literally telling the tool where to look. It's a clever idea, and local mode being free is a nice touch. But it's a Mac recording app aimed at Claude Code debugging, and I don't have a Claude Code debugging step in any of my projects to plug it into. So yeah, that's that.

**For my projects:** Nothing for my projects, it is a Claude Code bug-recording tool and none of my projects has a Claude Code debugging step to plug it into.

## 17. MALT - memory allocation profiler - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/08/002-process.png)
**Project:** [malt](https://github.com/memtt/malt)
**Source:** https://www.linuxlinks.com/malt-memory-allocation-profiler/ · **Karakeep:** `kgvzjh78nkmgxjcou224mrjz`

**In short:** MALT is a C++ memory allocation profiler that works by preloading a shared library, with a browser UI and HTML reports. I would say it is a solid utility for native debugging, but it does not land in any of my projects.

**Key points:**
- MALT (Malloc Tracker) profiles dynamic memory allocation in C, C++, Fortran and Rust, with experimental Python support.
- It intercepts allocation calls by preloading a shared library, so the application source code does not need changes.
- It reports call stacks, annotated source code, excessive consumption, allocation lifetimes, frequency and size distributions, outstanding allocations, peak usage and call graphs.
- Profiling data can be examined in an interactive browser interface, exported as JSON, or shared as standalone HTML reports.
- It is free and open source under the CeCILL-C licence, by Sébastien Valat and contributors.

**Details:** MALT is aimed at developers who want to understand allocation behaviour in native programs: excessive memory use, short-lived allocations, leaks and peak usage over time. The preload approach means it can be attached to an existing binary without rebuilding it, which is the part I find genuinely useful. The Python modes trade accuracy against overhead, and it can separate Python allocations from native ones. For my own work, though, nothing I run is a C or C++ service I would profile this way, so it stays a tool I would read about rather than deploy.

**For my projects:** Nothing for my projects, no C or C++ service I run that I would profile, so it does not land.

## 18. Meet Muse: Your Personal AI Agent, Now in the EU, by Meta Newsroom
![](https://about.fb.com/wp-content/uploads/2026/12/Jolly-EU-2-1.png?w=1200)
**Source:** https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/ · **Karakeep:** `di8kufl0q1cyvl2m75qj9jvo`

**In short:** Meta's personal AI agent Muse is now available in the EU, free with optional paid tiers, built on its own Spark model. I would say it is a consumer product aimed at billions of people, not something I would run in my homelab.

**Key points:**
- Personal AI agent from Meta, powered by Muse Spark, the first model from Meta Superintelligence Labs
- Now available in the EU as of December 7, 2026
- Free to use, with optional subscription plans for more usage
- Each user gets a dedicated virtual computer in the cloud for their data and logins
- Connects to Instagram, email, calendar and local EU retailers to carry out tasks
- Asks for approval before actions like sending email or making purchases

**Details:** So Meta's Muse is a consumer agent that runs tasks on your behalf, from booking travel to building trackers and dashboards, and it keeps working after you close the app. It is chat-first, works in the app or on WhatsApp, and each user gets their own virtual computer in the cloud where logins and data live.

The pitch is no learning curve and no technical experience needed, built for billions of people worldwide. That is the Meta angle, and it is fair to say the product is about consumer convenience and lock-in to their services, not about something I could self-host.

I would say it is interesting as a sign of where consumer agents are going, but it is cloud-locked and tied to Meta's ecosystem. That makes it not worth it for my setup.

**For my projects:** Nothing for my projects, it is a consumer agent running in Meta's cloud, not self-hostable software, so nothing in my projects has that job.

**Spark (agent-fleet):** borrow Muse's per-user virtual computer idea for isolated sandboxes around Paperclip agent runs

## 19. Teamtype - peer-to-peer collaborative text editing - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/08/text-editor-tools.jpg)
**Project:** [teamtype](https://github.com/teamtype/teamtype)
**Source:** https://www.linuxlinks.com/teamtype-peer-to-peer-collaborative-text-editing/ · **Karakeep:** `z8t0pbno9z0njvvd41v3k49i`

**In short:** Teamtype is a Rust-based peer-to-peer tool that lets several people edit the same local text files in their own editors over encrypted connections, with no central server. I would say it is a neat idea, but it does not land anywhere in my setup.

**Key points:**
- Real-time collaborative editing of local text files, editor-independent
- Encrypted peer-to-peer connections, no central collaboration server
- Directory-level sharing via a short connection code
- Plugins for Neovim and VS Code/VSCodium, integrations for JetBrains and TeXstudio
- Uses Automerge for conflict-free concurrent edits; local-first, keeps files on disk when disconnected
- Free and open source under the GNU AGPL v3.0, written in Rust

**Details:** Teamtype, formerly called Ethersync, lets people work on the same material without forcing everyone into one editor or a web app. A participant shares a directory and others join with a short connection code, with each collaborator keeping their own copy of the files that stay accessible offline. It runs on Linux, macOS and Android, synchronises across computers without user accounts, and works alongside conventional version control rather than replacing it. The JSON-RPC interface means more editors can be added. I read about it, I did not try it. It is a small, focused tool and the local-first angle is the bit I like, but there is no collaborative editing session anywhere in my projects, so it stays a curiosity.

**For my projects:** Nothing for my projects, collaborative editing of local text files; nothing in my projects has that job.

**Spark (homelab-2nd):** Opengist could borrow Teamtype's local-first peer sync so a gist stays editable offline and reconciles when peers reconnect

## 20. Minisforum M2 Pro: Gaming on Linux - Tiny Tina’s Wonderlands - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2026/11/Minisforum-M2-Pro-banner.png)
**Source:** https://www.linuxlinks.com/minisforum-m2-pro-gaming-linux-tiny-tinas-wonderlands/ · **Karakeep:** `ky2h1ehg0106kwwka91cd38o`

**In short:** This is a hardware benchmark of the Minisforum M2 Pro running Tiny Tina's Wonderlands on Linux, and it is not something I would run as software.

**Key points:**
- Tested on a Minisforum M2 Pro with a Core Ultra X7 358H and Intel Arc B390 graphics
- Arc B390 has 12 Xe3 cores sharing 32GB of LPDDR5X at 7467 MT/s
- Tiny Tina's Wonderlands was tested at 1920x1080 on CachyOS and Windows 11 across six presets
- CachyOS averaged 70 FPS at High and 104 FPS at Medium
- Windows 11 was about 5% to 11% ahead at the same preset
- Moving from Medium to High cost about 29% to 33% of average frame rate

**Details:** The article compares the M2 Pro's Intel Arc B390 against an AMD Radeon 890M and an NVIDIA GeForce RTX 3060 Ti in the same game. On the Arc B390, High came close to Low on the Radeon 890M, while the RTX 3060 Ti ran Badass at roughly the M2 Pro's Medium pace. The author would leave the machine in CachyOS, start at High, try a 60 FPS cap, and tune Volumetric Fog and Shadows first if needed. It is a useful mini PC gaming note, but it is hardware performance data rather than a tool, service or library.

**For my projects:** Nothing for my projects, It is a mini PC gaming benchmark; nothing in my projects is gaming hardware or a game runner, so it does not land.

## 21. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/raspberry-pi-5-cm5-and-500-series-now-support-suspend-to-ram · **Karakeep:** `uirvv5p1m2q4k7gbpiunj0lz`

**In short:** The Raspberry Pi Foundation shipped a preview of suspend to RAM for the Pi 5 family, sipping 230 to 370 mW in suspend. I would say it is a nice-to-have for Pi owners, but nothing lands in my projects.

**Key points:**
- Preview for Raspberry Pi 5, Compute Module 5, Pi 500 and Pi 500+ on the latest 64-bit Raspberry Pi OS
- Power draw in suspend measured between 230 mW and 370 mW, with SDRAM in self-refresh at around 25 mW and mains draw typically 450 mW, no more than 600 mW
- Kernel and userspace work by Peter Bailey, an intern who joined the Foundation this summer
- Setup requires a full bootloader re-flash via Raspberry Pi Imager, enabling beta software in raspi-config, and a full system upgrade
- Wake via power button, real-time clock, HDMI CEC or HDMI hot plug; USB and network boot are not recommended in the preview

**Details:** So this is a new middle power state for the Pi 5 family, sitting between On and Standby. Everything switches off except the memory, which holds the full system state, so apps simply pause and carry on after resume with no reboot. The cost is modest at 230 to 370 mW in suspend, with the SDRAM itself taking around 25 mW in self-refresh.

The work was done by Peter Bailey, an intern who joined this summer, who walked the Linux drivers the Pi 5 uses and added save and restore functions for devices that lost configuration on wake. To try it you re-flash the bootloader with the recovery image, enable beta access in raspi-config, and run a full upgrade. From there suspend is available in the desktop shutdown menu or via systemctl suspend.

**For my projects:** Nothing for my projects, Pi 5 suspend-to-RAM power management, and nothing in my projects runs on a Raspberry Pi.

## 22. Google’s AI Ported Fortran to Rust in 59 Minutes #gemini #rust #programming, by Better Stack
![](https://i.ytimg.com/vi/xXQc2vftUP4/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/xXQc2vftUP4 · **Karakeep:** `r3clwogfocibo7vuj3bmt53k`

**In short:** Google says an agent moved a 174,000-line Fortran ocean model to Rust in 59 minutes using Gemini 4 Argon, and the workflow behind it is public on GitHub. I would say the loop is the interesting part, not the headline.

**Key points:**
- FECOM coastal ocean simulation, used since the early 2000s and picked by NOAA for the US Coastal Forecast system
- Gemini 4 Argon inside anti-gravity, single prompt with hard rules: no unsafe Rust, at least 95% branch coverage, output matching the original across 100 random seeds
- Core solver rewritten as 13 Rust modules, all 100 runs matched the Fortran to 12 decimal places, about 1.88x faster and roughly half the memory
- Found about six bugs in the original, including a 32-bit integer overflow past 1,300 nodes
- Workflow is public as Migrate to Rust in the Google Skill Repo since October, also works in Claude Code and Codex 2, stops after five failed fixes

**Details:** The part I like is the verification loop rather than the speed claim. Before writing any Rust the agent compiled the original Fortran and saved its output for 100 seeds, and that output became the answer key for the new code. Then it ported, ran tests, read a panic, added a guard and re-ran everything. That is a sane way to port anything numerical, where reordering a couple of floating point operations can make results drift.

The workflow itself is reusable: point it at a repo and it records a baseline from the old code, plans, ports, and checks that output matches, asking before running cloned code. It will also work in Claude Code and Codex 2, so it is not locked to anti-gravity. I have not tried it, and 59 minutes on a 174,000-line model is the kind of number that deserves a second look, but the approach is the thing worth copying.

So yeah, that's that.

**For my projects:**
- code-factory: extend the Verifier stage with a baseline-then-verify loop: record output from the old code for N seeds, then check the new code matches to 12 decimal places before merge. Would fit if it is a language-migration workflow (Fortran to Rust), not a general stage agent, so it only earns its place when porting code rather than writing new features.

**Spark (code-factory):** Osiris could run this workflow to port the remaining Pharaoh engine code to Rust, using saved output from the original game as the answer key for every seed

## 23. Minarca - centralised data backup solution - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/01/Backup-software.png)
**Project:** [minarca](https://gitlab.com/ikus-soft/minarca)
**Source:** https://www.linuxlinks.com/minarca-centralised-data-backup-solution/ · **Karakeep:** `jl4msd6rb7oa4tegtx7fep6x`

**In short:** Minarca is a self-hosted, centralised backup server with cross-platform clients, built on rdiff-backup and licensed under AGPL v3.0. It looks like a tidy traditional backup tool, but nothing in my stack is crying out for a file-level backup server right now.

**Key points:**
- Self-hosted central backup server plus client apps for Linux, macOS and Windows
- Uses rdiff-backup: latest backup is a directly accessible mirror, history kept as reverse increments
- Web dashboard with status, logs, statistics; graphical client for sources, destinations and schedules
- Multi-tenant with per-user accounts, repositories and storage quotas; file and directory restore via web
- GNU Affero General Public License v3.0, written in Python, by IKUS Software Inc.
- Cross-platform clients, configurable retention, pre/post backup commands, SSH key and token administration

**Details:** Minarca is a backup product for the old-fashioned problem of keeping files safe across a mix of personal computers, workstations and servers. The server sits in the middle, clients push data to it, and the dashboard shows what happened. Because it leans on rdiff-backup, the newest backup is just a plain mirror you can browse without special tooling, which is the part I like. It also does multi-tenant accounts and quotas, so it is clearly aimed at small organisations as much as at one person. The honest caveat is that it is a file-level backup tool in a world where my durable data already lives on an OMV box and my database backups go to MinIO. I would say it is quite good at what it does, but it does not obviously close a gap I have open.

**For my projects:**
- homelab-2nd: sit next to the OMV durable storage and MinIO backup targets as a centralised file-level backup server for workstations. Would fit if no Kubernetes path or Helm chart mentioned, so it would need manual deployment outside Flux.

**Spark (homelab-2nd):** a small restore-drill job that pulls a random file from Minarca's rdiff-backup mirror and verifies it matches the source, closing the 'proof that a restore actually works' gap

## 24. LuxOS - lightweight Arch-based Linux distribution - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/04/Linux-Distributions.png)
**Project:** [luxos.lux-ai.cz/luxos.lux-ai.cz](https://luxos.lux-ai.cz)
**Source:** https://www.linuxlinks.com/luxos-lightweight-arch-based-linux-distribution/ · **Karakeep:** `d102wn74iqvw08ovrwgyk1tj`

**In short:** LuxOS is an Arch-based rolling distro with a custom Xfce desktop and its own package manager, aimed at newcomers. I would say it is neat but it has no place in my stack.

**Key points:**
- Based on Arch Linux with a rolling release model
- Customised Xfce desktop with a macOS-inspired look
- Replaces pacman with lux, built on libalpm, plus Flatpak
- Software from Arch repos, LuxOS repos, AUR and Flathub
- Own kernel build, automatic snapshots, sandboxing and encrypted storage
- x86_64 only, developed by Antonín Tomeček

**Details:** LuxOS is a lightweight Arch-based distribution that tries to be easy to set up, with automatic hardware configuration, low resource use and a customised Xfce desktop. It ships its own package manager called lux on top of libalpm, keeps the Arch repositories available and adds a graphical software centre. The rolling model means continuous updates rather than major upgrades, and automatic snapshots are there to recover from bad ones. It is desktop software through and through, so it does not map onto my k3s cluster or agent setup.

**For my projects:** Nothing for my projects, it is a desktop operating system, not a service, CLI or library I could run in my stack.

## 25. 12 Best Free and Open Source eBook Web Apps - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2023/06/ebook-32385-2.jpg)
**Source:** https://www.linuxlinks.com/best-free-open-source-ebook-web-apps/ · **Karakeep:** `ntb7xmbjohkdzypszjviyw97`

**In short:** LinuxLinks rounds up twelve free and open source eBook web apps, from Koodo Reader and Calibre-Web to Kavita, Komga and COPS. None of them land in my homelab, since I run no ebook library there.

**Key points:**
- Twelve apps listed: Koodo Reader, Calibre-Web, Readest, Kavita, Calibre-Web Automated, Komga, Grimmory, Talebook, Stump, BookOrbit, COPS, Homebranch
- All free and open source, web-based readers and library managers
- Komga targets comics and manga, Stump is a media server, BookOrbit covers audiobooks too
- COPS is a Calibre OPDS and HTML PHP server, Homebranch is an ebook management platform
- Roundup format with per-app portal pages, screenshots and links

**Details:** So this is a survey piece rather than a deep review. LinuxLinks names twelve self-hosted eBook web apps and points at portal pages for each, covering readers with library management like Koodo Reader and Readest, full library servers like Kavita, Grimmory, Talebook and Homebranch, and media servers like Komga and Stump. Calibre-Web shows up twice, once plain and once as the Automated build with extra automation.

I would say it is a decent starting list if I were setting up an ebook shelf, but that is not a job I have today. My files live in Nextcloud and my bookmarks in Karakeep, and nothing here replaces or extends either of those. The one interesting split is Komga for comics and manga against the rest for prose, and BookOrbit pulling audiobooks into the same tool. Otherwise it is twelve flavours of the same idea.

This time I can call it a day.

**For my projects:** Nothing for my projects, a self-hosted eBook library and web reader, and nothing in my projects has that job.

**Projects:**
- [Koodo Reader](https://github.com/koodo-reader/koodo-reader): A modern ebook manager and reader with sync and backup capacities for Windows, macOS, Linux, Android, iOS and Web.
- [Calibre-Web](https://github.com/kovidgoyal/calibre)
- [Readest](https://github.com/readest/readest): Readest is a modern, feature-rich ebook reader designed for avid readers offering seamless cross-platform access, powerful tools, and an intuitive interface to elevate your reading experience. - re...
- [Kavita](https://github.com/Kareadita/Kavita): Kavita is a fast, feature rich, cross platform reading server. Built with the goal of being a full solution for all your reading needs. Setup your own server and share your reading collection with ...
- [Calibre-Web Automated](https://github.com/kovidgoyal/calibre)
- [Komga](https://github.com/gotson/komga): Media server for comics/mangas/BDs/magazines/eBooks with API, OPDS, Kobo Sync and KOReader Sync support - gotson/komga.
- [Grimmory](https://github.com/grimmory-tools/grimmory): A self-hosted library for your ebooks, comics, and audiobooks - grimmory-tools/grimmory.
- [Talebook](https://github.com/talebook/talebook): 一个简单好用的个人书库. Contribute to talebook/talebook development by creating an account on GitHub.
- [Stump](https://github.com/stumpapp/stump): A free and open source comics, manga and digital book server with OPDS support - stumpapp/stump.
- [BookOrbit](https://github.com/bookorbit/bookorbit): BookOrbit: Your Reading Space. Contribute to bookorbit/bookorbit development by creating an account on GitHub.
- [COPS](https://github.com/seblucas/cops): Calibre OPDS (and HTML) PHP Server : web-based light alternative to Calibre content server / Calibre2OPDS to serve ebooks (epub, mobi, pdf, ...) - seblucas/cops.
- [Homebranch](https://github.com/Oghamark/homebranch): Contribute to Oghamark/homebranch development by creating an account on GitHub.

## 26. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/shelly-3-4-3-improves-flatpak-and-appimage-support-makes-aur-builds-friendlier · **Karakeep:** `ip94040q7bdvhwohhxppvncj`

**In short:** Shelly 3.4.3 is a new release of the open-source pacman alternative for Arch Linux, with friendlier AUR builds and better Flatpak and AppImage support. I would say it is a quite good job for Arch users, but it does not touch my k3s homelab.

**Key points:**
- Shelly 3.4.3, latest in the 3.4 series, released 7 December 2026.
- Modern open-source free pacman alternative for Arch Linux and derivatives.
- New Utilities page in the TUI brings repo management, database lock repair, permission repair and package cleanup.
- TUI gains localization with Brazilian Portuguese as the first complete locale.
- AUR builds no longer fail on local sources, VCS packages record a new commit, unselected packages are skipped.
- Flatpak and AppImage support improved: editable AppImage launch parameters, clickable AppStream URLs, version metadata in the Flatpak view.

**Details:** Shelly is a pacman alternative aimed at Arch Linux and derivatives, and 3.4.3 is a maintenance release on top of the 3.4 series. The headline change is a Utilities page in the TUI, bringing over maintenance tools that used to live only in the GTK app. AUR handling got friendlier too, with local sources no longer breaking builds and VCS packages recording a fresh commit after a successful -git upgrade.

There are smaller fixes worth noting. Service restarts now happen once a transaction finishes instead of interrupting it mid-update, interrupted update checks can no longer leave the system database locked, and unsigned repositories without detached signatures are handled correctly. The CLI gained zsh completions, standardized error messages and UTF-8 locale init before reading archives. The tray icon and translations were touched as well.

**For my projects:** Nothing for my projects, package manager for Arch Linux and derivatives, and nothing in my projects runs Arch or needs a pacman replacement.

## 27. Claude Just Helped Find a Possible Dwarf Planet #claude #astronomy #ai, by Better Stack
![](https://i.ytimg.com/vi/uL3MtxMhZDE/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/uL3MtxMhZDE · **Karakeep:** `zopkzxvkyil54ijmrgv227ug`

**In short:** Claude helped two software engineers and an AI researcher spot a possible dwarf planet in Rubin's 2025 data, and an independent check came back probably real. I would say it is a good astronomy story, not something I can run in my projects.

**Key points:**
- Two software engineers and an AI researcher found a possible dwarf planet, and a Rubin Observatory astronomer's independent check came back probably real.
- Rubin's 2025 data held a faint moving dot in a star-packed Milky Way strip; after Fable 5.2 found a bug in the orbit code, 50 billion orbits were tested and exactly one hit 13 archive photos from 2013 to 2019.
- The Minor Planet Center gave the object official designation 2017 HT119 on December 1.
- It is roughly the 50th largest known thing in the solar system and only borderline as a dwarf planet; its size and shape are still unmeasured.
- A Harvard astronomer on Rubin thinks Claude likely leaned on his team's open source tools, and his team found a different candidate in the same patch two weeks earlier without AI.

**Details:** I read about this rather than running anything. The story is that Claude went through research and found a faint moving dot in a crowded strip of the Milky Way in Rubin Observatory's 2025 data, where Rubin's own software had not searched. A few sightings are not proof, so they checked orbits against old telescope images; for a week they found nothing, which made it look suspicious. Fable 5.2 then found a bug in the orbit code, and after the fix one of 50 billion tested orbits matched 13 archive photos from 2013 to 2019 across two telescopes. That gave the object the official designation 2017 HT119 on December 1. It is probably real, but nobody has measured its size or shape yet. The Harvard astronomer who checked the data also thinks Claude may have leaned on open source tools his team built, and half a dozen amateurs contacted him in one week with AI-pulled possible finds.

**For my projects:** Nothing for my projects, No job in my projects does astronomy or orbital mechanics; this is a story about a discovery, not software I could run.

## 28. 15 Best Free and Open Source Graphical BitTorrent Clients - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2026/01/076-torrent.png)
**Source:** https://www.linuxlinks.com/best-free-open-source-graphical-bittorrent-clients/ · **Karakeep:** `rnbzy3ej8vdgjkbi7y7hkcqe`

**In short:** A roundup of fifteen free and open source graphical BitTorrent clients for Linux. I would say most of them are variations on the same theme, so the useful part is knowing which ones are worth a closer look.

**Key points:**
- Covers fifteen clients: qBittorrent, Gopeed, Motrix, BiglyBT, Tribler, Transmission, KTorrent, Fragments, Varia, TrguiNG, Deluge, PikaTorrent, Tremotesf, Planetary and Gabut
- Only free and open source software is eligible
- BitTorrent is a distributed peer-to-peer transfer protocol, faster than single-source HTTP or FTP for the same file
- Legitimate uses include public domain movies, indie music, books and Creative Commons software
- Tribler ships its own Tor-like onion routing network
- TrguiNG and Tremotesf are remote interfaces for Transmission rather than standalone clients

**Details:** Steve Emms at LinuxLinks has refreshed the usual list of graphical BitTorrent clients for Linux, and it reads like a catalogue of Qt, GTK and web front ends. qBittorrent is the one already running in my arr-stack, so that is the baseline. Transmission is the other name I would actually consider, because it is lightweight and cross-platform, and its remote interfaces (TrguiNG, Tremotesf, Planetary) suggest it slots into a headless setup. The rest are fine but mostly interchangeable: Motrix and Gopeed lean download-manager, Deluge is the old lightweight standby, BiglyBT is the feature-heavy one, and Fragments is the GNOME-native option. Tribler is the odd one out with its built-in onion routing, which is interesting but also a little bit wonky to trust for anything sensitive. Overall it is a useful reference page rather than a revelation, and I would treat it as a shortlist, not a recommendation.

**For my projects:**
- homelab-2nd: Replace qBittorrent in arr-stack with Transmission as the download client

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

## 29. Defalto - customer relationship management software - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2019/03/crm-customer-relationship-management-business-sales-marketing-system-concept2.jpg)
**Project:** [defalto](https://github.com/IT-Solutions4You/defalto)
**Source:** https://www.linuxlinks.com/defalto-customer-relationship-management-software/ · **Karakeep:** `sivw9zsq0opyxqbo7gbwjjoa`

**In short:** Defalto is a vtiger-derived CRM with leads, quotes, tickets and project tasks, and I would say it is not worth it for my setup.

**Key points:**
- Customer relationship management system derived from vtiger CRM
- Interconnected modules covering leads, sales, quotes, invoices, support tickets and projects
- Customisable navigation menus, record views and user permissions
- Written in PHP and JavaScript
- Licensed under GNU AGPL v3.0 and vtiger CRM Public License v1.0
- Developer is IT-Solutions4You s.r.o.

**Details:** Defalto is a free and open source CRM that pulls customer work into one place: organisations, correspondence, products, support requests, quotations, orders and invoices. It also does marketing campaigns, product catalogues, margin calculations, calendar and activity management, project tasks and document management. Administrators can configure which modules users see and organise the interface around team responsibilities. That is a lot of sales and support machinery, but I do not have a CRM line in any of my projects, so there is nothing for it to replace or sit next to. It is server software I could run, yet the job it does just does not land anywhere in my homelab or factory.

**For my projects:** Nothing for my projects, CRM is not a job any of my projects has, so there is nothing for it to replace or sit next to.

## 30. One-year update on Meta’s compliance with Australia’s social media ban, by Meta Newsroom
![](https://about.fb.com/wp-content/uploads/2021/10/meta-social-16x9-1.jpg?w=1200)
**Source:** https://about.fb.com/news/2026/12/one-year-update-on-metas-compliance-with-australias-social-media-ban/ · **Karakeep:** `zq9okw4cit8ol8z5qomwu69u`

**In short:** Meta says it removed 1.53 million under-16 accounts in Australia over a year and keeps tweaking AI detection. It reads like compliance theatre with a big number attached, so I would say it is not worth my attention.

**Key points:**
- Over 1.53 million Facebook and Instagram accounts removed in Australia by 30 November 2026.
- Instagram 1,059,000 and Facebook 477,000, for a total of 1,536,000 accounts.
- The initial rollout from 4-11 December 2025 removed over 500,000 accounts.
- 2026 changes include proactive AI enforcement, easier reporting, AI-supported review and stronger re-registration blocks.
- The figures count accounts, not people, and one person can have more than one account.

**Details:** Meta's one-year update on Australia's under-16 social media ban says it removed access to over 1.53 million Facebook and Instagram accounts assessed as belonging to people under 16. That is up from more than 750,000 reported in the August 2026 update. The company says it has strengthened AI detection, made reporting easier for parents and the community, added AI-supported review of reports, and improved detection of re-registration after removal. It also says understanding age online is not a one-off check and that it will keep testing and refining the measures. Meta reports this activity to the eSafety Commissioner. The numbers are large, but they are account counts, not people, so they do not tell me how many children were actually kept off the platforms.

**For my projects:** Nothing for my projects, Age-gated account removal on a social platform is not a job any of my services has, and this is a corporate compliance announcement I cannot run.

## 31. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/cairo-dock-3-7-improves-cosmic-and-wayfire-support-drops-gnome-50-support · **Karakeep:** `vq3h7b57cbg4ocjzsi0hkht5`

**In short:** Cairo-Dock 3.7 is a Linux dock application with better COSMIC and Wayfire support, plus a few security and integration changes. It is a nice desktop toy, but it does not land in any of my projects.

**Key points:**
- Released as a major update, coming a year after Cairo-Dock 3.6
- Adds tracking of window overlaps with the dock on Wayfire and COSMIC
- Adds keybinding support on Wayfire and basic Wayland support for the Xgamma plugin via wlr_gamma_control
- Removes proxy settings and now always uses the system proxy
- Stores saved Mail plugin passwords in the system keyring instead of plaintext
- Drops GNOME 50 and later X11 session support

**Details:** Cairo-Dock 3.7 improves the dock on newer Wayland desktops, especially Wayfire and COSMIC, and adds better integration for Xfce, Cinnamon and MATE. It also scales dock size differently on Wayland and X11, improves minimize positions in subdocks, and unifies the desktop integration plugins into one. The Global menu plugin is now stable, and the minimum required GLib version is 2.40. GNOME 50 users lose the X11 session, so the devs point them at supported Wayland desktops or X11 alternatives. I read this as a maintenance and modernisation release for people who want a dock, not as something that touches my homelab or agent setup.

**For my projects:** Nothing for my projects, It is a desktop dock for Wayland and X11 sessions, and none of my projects run a desktop environment that would use it.

**Spark (homelab-2nd):** No spark; this is a desktop shell toy with no path into the cluster or agent stack.

## 32. CWIST - C web framework and application server - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2026/01/036-framework.png)
**Project:** [CWIST](https://github.com/c4punks/CWIST)
**Source:** https://www.linuxlinks.com/cwist-c-web-framework-application-server/ · **Karakeep:** `clcqqqaoorna4hfhylblkjkd`

**In short:** CWIST is a C web framework and application server with a long feature list, but it does not fit anything I run.

**Key points:**
- C web framework and application server from C4Punks contributors
- MIT licence, runs on Linux, macOS and BSD
- HTTP/1.1, HTTP/2 and HTTP/3 over QUIC, plus WebSocket and WebTransport
- Event reactor using io_uring, epoll or kqueue, or a thread-pool mode
- Integrated SQLite support with ORM and migrations
- gRPC, OpenAPI generation, session handling and WebAssembly support

**Details:** CWIST is a C web framework and application server from C4Punks contributors, MIT licensed, and it runs on Linux, macOS and BSD. It bundles routing, middleware, SQLite with an ORM and migrations, templates, sessions, security checks, gRPC, OpenAPI generation and health checks. Networking can use an event reactor with io_uring, epoll or kqueue, or a thread-pool mode, and it supports HTTP/3 over QUIC, WebSocket and WebTransport. It also targets WASI and embedded systems. It sounds like a lot in one box, and I would say the real question is whether any of my projects needs a hand-built C server rather than an existing app. None does, so this is one to read about, not run.

**For my projects:** Nothing for my projects, a C web framework is a tool for building servers, not one I would run, and no project needs a hand-built C server in place of its existing apps.

## 33. Researchers Just Broke BitLocker’s PIN Lockout #bitlocker #encryption #cybersecurity, by Better Stack
![](https://i.ytimg.com/vi/IyNVc4NYDa8/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/IyNVc4NYDa8 · **Karakeep:** `op0m4n6mdvyst1sc7tgmyeef`

**In short:** TU Berlin researchers cut a BitLocker 6-digit PIN brute force from 19 years to 20 days by wiring a cheap board onto the motherboard flash chip to reset the TPM's wrong-guess counter, bypassing RPMC on Winbond flash and AMD firmware. For me, not actionable: it is research about a hardware attack, not something I can run.

**Key points:**
- BitLocker PIN checked by TPM, locks out after 32 wrong guesses then one try every 10 minutes
- A 6-digit PIN (1 million combos) should take ~19 years; researchers got ~34 guesses/min, 20 days worst case
- TPM runs as firmware inside the CPU and writes wrong-guess count to motherboard flash, which is the weak point
- Winbond flash leaks its secret key on brief power cut; AMD firmware never verifies the count increased
- AMD scored it 5.1/10 and plans firmware updates through February; Winbond still looking into it
- Fix tip from the paper: use an 8-digit PIN, pushing worst case to ~6 years

**Details:** So the pin gets checked by the TPM, which locks you out after 32 wrong guesses and then gives one try every 10 minutes. Six digits is a million combinations, so that should take around 19 years. The trouble is that on most modern PCs the TPM is not its own chip anymore, it runs as firmware inside the processor and writes its wrong guesses to the motherboard's flash chip. The TU Berlin team wired a cheap custom board onto that flash, tore out the last page after each round of guesses, and found two ways around the RPMC counter meant to catch exactly that: Winbond chips leak their secret key on a brief power cut, and AMD firmware never checks the count actually went up. On a Framework laptop that got about 34 guesses a minute, so 20 days worst case, and a 4-digit Windows Hello PIN in 40 hours instead of 69 days. Someone does need the laptop in their hands, opened up with a board wired in for up to three weeks. AMD plans firmware updates out to February, Winbond has not promised a fix, and Microsoft called the Hello report moderate severity with no CVE. The paper's own tip is to make the pin 8 digits, which pushes the worst case to about 6 years.

**For my projects:** Nothing for my projects, BitLocker PIN brute-force is a hardware research attack, not software I can run, and nothing in my projects has that job.

## 34. Overleaf - collaborative LaTeX editor - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/08/text-editor-tools.jpg)
**Project:** [overleaf](https://github.com/overleaf/overleaf)
**Source:** https://www.linuxlinks.com/overleaf-collaborative-latex-editor/ · **Karakeep:** `j8nnj6qvx358o2crmi83sqy4`

**In short:** Overleaf is a collaborative web LaTeX editor with a self-hosted Community Edition, and it looks useful for academic teams, but I have no LaTeX workflow to attach it to.

**Key points:**
- Web-based LaTeX editor for papers, theses, reports and books
- Real-time collaborative editing, source-to-PDF sync and built-in PDF viewer
- Self-hosted Community Edition under AGPL v3.0
- Hosted service and Server Pro add functionality beyond Community Edition
- Written in JavaScript and TypeScript

**Details:** Overleaf puts source editing, compilation and PDF viewing in one browser interface, which is the main appeal for people who do not want to set up a local LaTeX environment. It handles multi-file projects, BibTeX and BibLaTeX bibliographies, templates, history and real-time collaboration. The Community Edition can run on your own infrastructure, but the hosted and Server Pro versions carry the extra features. For me the catch is simple: I do not have a LaTeX or shared document authoring line in my projects, so this would just be another web app to maintain.

**For my projects:** Nothing for my projects, I have no LaTeX or shared document authoring line in my projects, so this would just be another web app to maintain.

## 35. Claude Code Can Watch Videos Now… Sort Of #claude #ai #programming, by Better Stack
![](https://i.ytimg.com/vi/XecpPidFoFA/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/XecpPidFoFA · **Karakeep:** `jw121xjds9aog7lkk9awbv3j`

**In short:** Claude Code apparently gained some ability to watch videos, though the title's 'sort of' suggests it is partial and rough. I cannot verify the details because the body was not available.

**Key points:**
- Title: 'Claude Code Can Watch Videos Now… Sort Of'
- Source: Better Stack, published as a YouTube Short
- No article text could be fetched, so versions, prices and licence details are not available
- The hedged title implies the feature is limited or experimental rather than complete

**Details:** The title is the whole story here. Better Stack posted a short claiming Claude Code can now watch videos, with a 'sort of' qualifier that usually means the capability is partial, flaky or constrained. Since the body never loaded, I cannot say what formats it handles, how it ingests them, or whether it is a real feature or a workaround. From the title alone it reads like a developer tool picking up multimodal input, which is plausible for an agent CLI but not something I can judge without the demo. My read is that it is interesting only if it turns out to be stable and cheap to use.

**For my projects:** Nothing for my projects, It is a coding agent feature, and none of my projects has a stage that ingests or watches video.
