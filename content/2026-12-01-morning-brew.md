---
date: 2026-12-01
slug: 2026-12-01-morning-brew
tags: Django, Content Management Systems, Wagtail, Bootstrap, Wagtail CRX, Linux, Open Source Software, GUI Applications, Note Taking, Productivity Software, Signal Identification, Software Defined Radio, Artemis, Radio Frequency
---

Morning Brew for 2026-12-01: 39 items written from 42 hoarded bookmarks and feeds, 3 dropped after a failed retry.

### RSS

## 1. Building the FASTEST (Small Form Factor) Windows XP Gaming PC, by Craft Computing
![](https://i.ytimg.com/vi/3aB5QIFhwLM/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=3aB5QIFhwLM · **Karakeep:** `izw2s1tlsjbsaty4k2yqrjwg`

**In short:** Jeff from Craft Computing rebuilt his retro gaming box a third time, this time as a tiny Windows XP machine on an LGA 1155 board, and I would say it finally works. It is a fun watch, not something my rack needs.

**Key points:**
- Third attempt at a small form factor retro PC: two Windows 98 builds failed on driver, IRQ and overheating issues before he switched to Windows XP.
- Base is an Asus P8H61 ITX board with an i7 2600 (Sandy Bridge, 4 cores at 3.4 GHz), with hyperthreading disabled because XP era games waste the extra threads.
- He recommends an i5 3570 Ivy Bridge instead, about $15 on eBay, roughly 15% faster single thread and 20 watts lower power.
- Graphics is an EVGA GT740 with 384 CUDA cores, picked up for $50 two years ago; Nvidia kept XP drivers up to the GTX 750 series (Maxwell).
- Windows XP is limited to 3.5 GB RAM as a 32-bit OS, and the 64-bit version is useless for gaming.
- Most expensive part is the aluminium ITX case plus PCIe riser at around $110, while a Sandy Bridge board or i7 2600 goes for about $30.

**Details:** The story is really three builds. The first thin client with a Via Eden 1 GHz overheated, the second Atom D510 build fought hard-coded IRQs and PCI-only graphics, so games from 2000 onwards crawled at 640x480. The lesson is that Windows 98 on modern hardware is basically doomed, and moving the goalposts to XP opened up PCIe, a decade of driver support and a 15 year game library. So XP fills the gap between DOSBox for pre-1995 and anything modern post-2010.

It is a read about someone else's bench work for me, and I read it as nostalgia with a decent engineering lesson: re-evaluate the goal instead of grinding the same dead end. He also notes the XP build still crashes randomly in Thief and Thief 2 on original executables, so even the success has quirks. Not worth replicating in my place, as my retro itch is covered by emulators anyway.

**For my projects:** Nothing for my projects, a physical retro Windows XP gaming box is hardware to assemble, not software I could run, and emulators already cover the retro itch.

**Spark (morning-brew):** Osiris Web and OpenPharaoh Web could get a small build note section in the blog tracking Pharaoh running in the browser the way this video tracks retro PC builds

## 2. Wagtail CRX - website development extensions for Wagtail - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/10/web-content-management-systems.jpg)
**Project:** [coderedcms](https://github.com/coderedcorp/coderedcms)
**Source:** https://www.linuxlinks.com/wagtail-crx-website-development-extensions-wagtail/ · **Karakeep:** `ie65oilzzkap0d6lwmwmyum6`

**In short:** Wagtail CRX, formerly CodeRed CMS, is a set of extensions for Wagtail that adds ready-made page types, Bootstrap blocks and form building for corporate sites. Solid for agencies, I would say, and for me it's not worth it.

**Key points:**
- Formerly known as CodeRed CMS, developed by CodeRed LLC
- Builds on Wagtail rather than forking it, and uses Bootstrap for responsive layouts
- Free and open source under the BSD 3-Clause licence
- Written in Python, on top of Django
- Adds form builder with multi-step forms, article and event page types, site search, SEO settings and Mailchimp integration

**Details:** So the idea here is that a business website always needs the same bits, so CRX ships them as predefined StreamField blocks, hero sections, carousels, forms with conditional logic and a Calendar of events, and you keep full Django underneath for anything custom. That is a quite good job of removing the boring 80 percent of agency work, and the licence is permissive, BSD 3-Clause.
On top of that it bundles Google Analytics integration, page-level SEO metadata, a filterable site search and a store locator with Google Maps blocks. All sensible, and nothing exotic.
I read about this, I did not run it, so my take is a desk judgement. It looks well put together, yet it solves a job my homelab simply has no line for, and the one site I publish is a static marmite build on GitHub Pages where a Django backend would be too much. So yeah, nice project, wrong shelf.
So yeah, that's that.

**For my projects:** Nothing for my projects, it builds corporate marketing sites on Django and Wagtail, a job no line of my projects has, and the one site I publish is a static marmite build where a Django backend would be too much.

**Spark (morning-brew):** steal its predefined blocks idea and make a small set of ready-made marmite partials for the blog, hero, gallery and post-card, so new pages on gulasz101.github.io start from stamped sections instead of hand-written HTML

## 3. 29 Best Free and Open Source Linux General Purpose GUI Note Apps - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2022/02/writing-tools.jpg)
**Source:** https://www.linuxlinks.com/best-free-open-source-linux-general-purpose-gui-note-apps/ · **Karakeep:** `hxcw7edlsaioey6p6sj1tily`

**In short:** LinuxLinks rounds up 29 free and open source general purpose GUI note apps for Linux, from Joplin and Trilium down to small GTK ones. These are desktop clients, and most of the interesting ones are the self-hosted sync side, so it is a nice list rather than a must have.

**Key points:**
- 29 apps in the roundup, all free and open source, Linux only
- Joplin: note taking and to-do app with synchronisation
- Trilium and CherryTree: hierarchical note taking
- QOwnNotes: plain-text markdown notepad with ownCloud integration
- Lockbook: encrypted notebook, Notesnook focused on privacy
- mnemo: local-first note taking on the Typst ecosystem

**Details:** So LinuxLinks has done one of its mega roundups again, this time 29 general purpose GUI note apps for the Linux desktop. The format is the usual table with one line per app, so you get the pitch and not much depth, and the honest verdict is that it works as a shopping list. The spread is wide: full synchronisation apps like Joplin and Simplenote, hierarchical ones like Trilium, CherryTree and FeatherNotes, local-first and encrypted takes like Lockbook, HelixNotes and mnemo, and even a Vim-inspired one and a Typst-based one. Most of these are single desktop clients with no proper server, backup story or metrics, which on my cluster means they would go in without a fight.

**For my projects:**
- homelab-2nd: Trilium or Joplin could sit next to karakeep as a proper note store for longer reference material, exposed through a Cloudflare Tunnel. Would fit if almost all of these are desktop-only clients, so the one that goes in needs a real server and sync path on the k3s cluster.

**Projects:**
- [Joplin](https://joplinapp.org/): Joplin, the open source note-taking application.
- [Trilium Notes](https://github.com/TriliumNext/Trilium): Build your personal knowledge base with Trilium Notes - TriliumNext/Trilium.
- [CherryTree](https://www.giuspen.com/cherrytree/): CherryTree &#8211; giuspen.
- [TagSpaces](https://www.tagspaces.org/): TagSpaces is a free, open-source file organizer for Windows, macOS, Linux, and the web. Tag files and folders, take notes, and manage your digital life—100% offline, no login.
- [VNote](https://github.com/vnotex/vnote): A pleasant note-taking platform with native speed, majoring in Markdown, MindMap, Typst, and plain text. - vnotex/vnote.
- [Simplenote](https://github.com/Automattic/simplenote-electron): Simplenote for Web, Windows, and Linux. Contribute to Automattic/simplenote-electron development by creating an account on GitHub.
- [Notesnook](https://github.com/streetwriters/notesnook): A fully open source &amp; end-to-end encrypted note taking alternative to Evernote. - streetwriters/notesnook.
- [QOwnNotes](https://github.com/pbek/QOwnNotes): QOwnNotes is a plain-text file notepad and todo-list manager with Markdown support and Nextcloud / ownCloud integration. - pbek/QOwnNotes.
- [tomboy-ng](https://github.com/tomboy-notes/tomboy-ng): Next generation of Tomboy. Contribute to tomboy-notes/tomboy-ng development by creating an account on GitHub.
- [Beaver Notes](https://github.com/Beaver-Notes/Beaver-Notes): Open-source, local-first workspace for notes, projects, and meetings. Your data stays yours. - Beaver-Notes/Beaver-Notes.
- [Iotas](https://gitlab.gnome.org/World/iotas): World / Iotas · GitLab.
- [Gnote](https://gitlab.gnome.org/GNOME/gnote): GNOME / gnote · GitLab.
- [KleverNotes](https://apps.kde.org/klevernotes/): Take and manage your notes.
- [Lockbook](https://github.com/lockbook/lockbook): Encrypted notebook. Contribute to lockbook/lockbook development by creating an account on GitHub.

## 4. We do a lot of teardowns, and sometimes the product fights back. 🔋, by Framework
![](https://i.ytimg.com/vi/Z0Jh63LI3Yk/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/Z0Jh63LI3Yk · **Karakeep:** `ij4xx9tto6udzwfzhnq9w1w6`

**In short:** A Framework teardown short about their laptop's weird touchpad design, where the buttons live on the keyboard membrane instead of the touchpad. I read it as a fun engineering footnote and I would say it's not worth it for my projects.

**Key points:**
- Framework posted a short video about doing teardowns of their own product
- The touchpad buttons are on the keyboard membrane, not the touchpad PCB
- The touchpad PCB is separate from the buttons, which sit on the keyboard matrix
- The entire touchpad is clickable, unlike the Logitech approach
- The whole touchpad module is mounted onto the front of the keyboard

**Details:** This is a short Framework video where they walk through a teardown of the laptop and find something odd. The mouse buttons are not part of the touchpad at all, they are a separate set of buttons wired onto the keyboard matrix. So pressing the top corner of the touchpad actually sends a keyboard event, which the person filming calls crazy.
And on top of that the whole touchpad is clickable, so they mounted the entire module onto the front of the keyboard instead of going for dedicated keys like the Logitech parts. It is honest teardown talk from the company about its own design, which I find quite good, but there is nothing here I can run or deploy.
No number, no version, just a keyboard membrane doing double duty. So yeah, that's that.

**For my projects:** Nothing for my projects, it is a laptop teardown video, not software I could run, so no deployment or service in my projects does this job.

**Spark (morning-brew):** nothing to run here either, the honest teardown format is the only takeaway, and that is a tone note not a build

## 5. Artemis - radio frequency signal identification - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/06/039-radio-antenna.png)
**Project:** [Artemis](https://github.com/AresValley/Artemis)
**Source:** https://www.linuxlinks.com/artemis-radio-frequency-signal-identification/ · **Karakeep:** `jxgvhvf2lh1ntdo2khfkpuxl`

**In short:** Artemis is a Python desktop app that helps identify radio frequency signals against a community database, and it is a lovely piece of niche kit that has nothing to do with anything I run.

**Key points:**
- Reference tool for identifying RF signals, pairs with a software-defined radio receiver
- Built on the community Signal Identification Wiki, database covers more than 580 recognised signals
- Filters by frequency, bandwidth, modulation, transmission mode and ACF values
- Free and open source, GNU General Public License v3.0
- Written in Python by AresValley, runs on Linux, macOS and Windows

**Details:** Artemis does not listen for you. It sits next to an SDR receiver, so you still need the dongle and the antenna, and when something weird shows up on the waterfall you compare its measured characteristics against a database of over 580 signals taken from the SigIDWiki community. You narrow the suspects down by frequency, bandwidth, modulation and ACF values, and you can attach waterfall images, recordings and notes to each observation, so it doubles as a personal logbook of what you have caught.

There is a built in audio player for reference recordings, Markdown descriptions, custom tags and categories, and offline import of the whole reference database. It even tracks space weather with solar imagery and D-region absorption predictions, which is a nice touch for judging propagation. It looks quite good for what it is.

The catch for me is the front half: none of my machines demodulates the air, and no line of my projects has a job for identifying radio transmissions. I would say it is not worth it for me, though if I ever plug an rtl-sdr stick into the homelab for fun this would be the companion app.

So yeah, that's that.

**For my projects:** Nothing for my projects, it identifies radio frequency signals from a software-defined radio receiver, and no service or project in my lane listens to the air, so there is no job for it anywhere.

**Spark (homelab-2nd):** plug a cheap rtl-sdr stick into the cluster and point Artemis at it as a weekend toy, so the homelab gets a waterfall of the local airwaves next to Node-RED's Zigbee view

## 6. OpenAI and AWS expand partnership at re:Invent, by OpenAI
![](https://images.ctfassets.net/kftzwdyauwt9/3LqS85T7rW62goNRkfPevN/f46756085ee4c5f743e775af131f55de/openai-and-aws-expand-partnership-at-re-invent-social.png?w=1600&h=900&fit=fill)
**Source:** https://openai.com/index/openai-aws-reinvent-2026/ · **Karakeep:** `kmwo456e8e9hh0te978755mm`

**In short:** OpenAI and AWS are deepening their enterprise partnership: GPT-6 Cyber models on Bedrock, up to $25 million in credits, and a joint forward deployed engineering programme. It is a sales announcement wearing a security outfit, and none of it is something I could run.

**Key points:**
- GPT-6 Cyber available through Daybreak Red, GPT-6 Sol and GPT-6 Luna through Daybreak Blue, for red teaming and finding exploitable flaws
- GPT-6.2 Cyber coming soon to Bedrock, claimed stronger cyber performance and more efficient token use
- Up to $25 million in OpenAI-funded AWS credits, $50,000 per eligible customer, expiring March 31, 2027
- AWS Continuum for code vulnerabilities to be connected with Daybreak so patches can be tested before ship
- Amazon Bedrock Managed Agents for OpenAI in public preview, and Codex usable on Bedrock
- Joint forward deployed engineering programme with AWS, OpenAI and OpenAI Deployment Company staff; JPMorgan Chase, Robinhood and Notion quoted

**Details:** OpenAI and AWS used re:Invent to expand the partnership around putting OpenAI models into enterprise environments, so now there are Cyber models on Amazon Bedrock, Daybreak Red and Daybreak Blue tiers, and a claimed $25 million pool of credits at $50,000 a customer. In less than six months on Bedrock OpenAI models have supposedly grown faster than any other provider, which is the sort of number that only makes sense on a slide.

The pieces with real substance are the Continuum and Daybreak pairing, where AWS environment evidence like network paths and access permissions decides which vulnerabilities are worth fixing, and the forward deployed engineering programme, which is a joint consulting offering first and a product second. JPMorgan uses it for red teaming, Robinhood and Notion are quoted as early co-design partners.

Initial feedback is that it is enterprise theatre, and yeah, the security workflow itself is a decent idea, but every part lives on Bedrock, Daybreak and Continuum, so it is cloud-locked by construction.

**For my projects:** Nothing for my projects, it is a Bedrock and Daybreak hosted enterprise service with no self-hostable piece, so no stage in code-factory or the homelab can touch it.

## 7. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/cosmic-1-12-desktop-environment-released-with-cosmic-theme-constellations · **Karakeep:** `zwqoyxuqi9u36mw8442tv5kl`

**In short:** System76 shipped COSMIC 1.12, a Rust-based desktop environment, five weeks after 1.11, and the headline is eight bundled theme constellations. It reads like a steady point release, quite good job, but nothing in it pulls me off my current desktops.

**Key points:**
- COSMIC 1.12 released by System76 on 1 December 2026, five weeks after 1.11
- Eight new themes: COSMIC, Dune, Mirror Grove, Still Peaks and four Universe colour variants
- Themes are editable and exportable, in Dark and Light flavours
- COSMIC Files gains trash thumbnails, mounted drives in move and copy dialogs, and OneDrive mounts
- Screen sharing now requires explicitly picking a source, closing a privacy gap
- JPEG XL handling switched to jxl-rs in COSMIC Background and COSMIC Files

**Details:** COSMIC is System76's Rust desktop, and 1.12 is a polish release. The Theme Constellations bundle wallpaper, accent colours, icons and fonts, and they can be edited and exported if you want to carry them to another install. Settings got pointer size options, natural touchpad scrolling is now the default, and window decorations default to server-side, which I would say is a slightly wonky choice for Wayland purists, but they ship an environment variable to disable XWayland entirely.

COSMIC Files is the part I actually rate: thumbnails in the trash view, mounted drives showing up in move and copy dialogs, and OneDrive mounts, so remote storage is slowly getting first-class. The portal now makes you pick a screen share source explicitly, which is a proper privacy fix. Store remembers the discrete GPU per app and launches with cgroups, so it is thinking about real desktop problems.

It is all desktop furniture though. Nothing here is server software, so there is nothing to run headless on my boxes.

**For my projects:** Nothing for my projects, a desktop environment is interactive desktop furniture, and nothing in my projects runs a headless machine that could use COSMIC, so there is nothing to replace or extend.

## 8. 14 Best Free and Open Source Sticky Note Applications - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/04/top-view-sticky-notes-with-list.jpg)
**Source:** https://www.linuxlinks.com/best-sticky-note-applications/ · **Karakeep:** `zmh14k4abitw5of4epnnz1j8`

**In short:** A LinuxLinks roundup of 14 free and open source sticky note applications, from desktop widgets to terminal ones. It is a decent browsing list, but none of them does a job my projects need.

**Key points:**
- 14 apps covered, all free and open source, published 1 December 2026 by Steve Emms on LinuxLinks.
- The list: Sticky, PrimeNote, NoteSH, KNotes, Xpad, Sticky Notes (GNOME), Notejot, MyNotes, xfce4-notes-plugin, redthread, Pad, Jorts, LinSticky and Clues.
- NoteSH and redthread are terminal based, KNotes is Qt based, xfce4-notes-plugin is an Xfce plugin.
- A commenter points out KNotes is no longer part of KDE Gear since the 24.08 release; the author says it still gets commits.
- Clues is the odd one out, a sticky notes app with connections between notes; Xpad gets two endorsements in the comments for running on most Linux and BSD distros.

**Details:** So this is the familiar LinuxLinks format: one paragraph of framing about information overload, then fourteen one-liners, each with a portal page behind it. The framing favours local, cloud-free software with no vendor lock-in, which is a fair bias for sticky notes, and the notes have text search like any digital notebook.

The interesting entries are the terminal ones. NoteSH is sticky notes in a terminal, and redthread bills itself as a sticky-note pegboard for your terminal, which sounds like a poor person's kanban. Clues adds connections between notes, so it is drifting towards a graph of scraps. Everything else is the expected desktop applet parade.

Honestly, all of this is solved for me. Captured scraps live in Karakeep, quick throwaway text lives in Opengist, and anything worth keeping gets a file. A desktop sticky widget would be a step backwards. It is a nice list to keep as a reference, that is all. So yeah, that's that.

**For my projects:** Nothing for my projects, these are single-user desktop sticky note widgets, and no line of my homelab or agent projects needs a GUI note scraps job that Karakeep, Opengist and plain files do not already cover.

**Projects:**
- [Sticky](https://github.com/garand/sticky)
- [PrimeNote](https://gitlab.com/william.belanger/primenote): William Belanger / PrimeNote · GitLab.
- [NoteSH](https://github.com/Cvaniak/NoteSH): NoteSH fully functional sticky notes App in your Terminal!
- [KNotes](https://apps.kde.org/knotes/): Sticky notes application.
- [Xpad](https://launchpad.net/xpad): Xpad in Launchpad.
- [Sticky Notes](https://github.com/li-zheng-hao/StickyNotes)
- [Notejot](https://github.com/lainsce/notejot)
- [MyNotes](https://sourceforge.net/projects/my-notes/): Download MyNotes for free. Sticky notes/post-it application for linux. MyNotes is a sticky notes/post-it application. Notes are created using the system tray icon.
- [xfce4-notes-plugin](https://gitlab.xfce.org/panel-plugins/xfce4-notes-plugin)
- [redthread](https://github.com/B33pBeeps/redthread): A sticky-note pegboard TUI for your terminal — drag notes around an ASCII corkboard, dangle red strings between them, switch through named boards. Mouse-first, written in Go. - B33pBeeps/redthread.
- [Pad](https://github.com/mariocesar/pad): A sticky note for your desktop, saved as you type. GTK 4 and Vala. - mariocesar/pad.
- [Jorts](https://github.com/elly-code/jorts): Neither jeans nor shorts, just like jorts. A sticky notes app for elementary OS - elly-code/jorts.
- [LinSticky](https://github.com/pavel-glukhov/linsticky): Sticky Notes for Linux. Contribute to pavel-glukhov/linsticky development by creating an account on GitHub.
- [Clues](https://github.com/mucahit-sahin/CluesApp): Contribute to mucahit-sahin/CluesApp development by creating an account on GitHub.

## 9. GIMP FINALLY HAS A SHAPE TOOL, by Brodie Robertson
![](https://i.ytimg.com/vi/SSnTgRVPcSM/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=SSnTgRVPcSM · **Karakeep:** `sx0zffr4me7pt1o9dd4v0stf`

**In short:** GIMP finally has a dedicated shape tool, in development builds heading for the 3.4 release, a quarter of a century after the first request. I would say it's a fun milestone and I don't need it, but yeah, good for them.

**Key points:**
- The shape tool exists in GIMP's development version and is planned for the 3.4 release.
- It draws lines, rectangles, ellipses, polygons, stars and spirals, as vector layers or on raster layers.
- The first public request dates back to 23 November 2001 on the old GNOME Bugzilla.
- Vector layers came from a 2006 Google Summer of Code project but were only merged in the 3.2 release this year.
- The 3.4 release also brings a new XEF file format, autosaving, more CMYK support and re-enabled OpenCL GPU rendering.
- A Gfig shape plugin has existed since 1997, so the real problem was discoverability.

**Details:** So the foundational meme of Linux computing is dead: GIMP has an actual shape tool. You could always draw circles in it, sure, but you needed the ellipse tool plus stroke selection plus some patience, so the joke was fair. The new tool draws shapes straight on the canvas as vectors or rasters, with fill and stroke settings like the other vector layers. The long delay was mostly choice: the project went for a proper extensible implementation built on vector layers and non-destructive editing, and GIMP is a small volunteer project, so what is not a priority is seriously not a priority.

It is in a compiled development build now, so nobody has to compile it themselves. The 3.4 release around it sounds decent too, with autosaving and OpenCL back. Verdict: wonky wait finally over, and the GIMP folks leaning into the memes is quite good job on their part.

For my stack I don't do photo or raster editing at all, I generate images, so this one stays a curiosity. This time I can call it a day.

**For my projects:** Nothing for my projects, it is a desktop raster editor and my image lane is generative, so no project has a manual editing job for it.

**Spark (ideogram4-local):** Matejko could pipe generated images through GIMP's batch mode as a post-processing step for crops, fills and shape overlays before they land on the Image Studio board

## 10. Why Is the M1 Still So Good For Local AI?, by Kai
![](https://i.ytimg.com/vi/yaqm5wg1XXs/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=yaqm5wg1XXs · **Karakeep:** `vglwvhkw9l8atmalrvsekznt`

**In short:** A video arguing the M1 Max and Ultra are still good for local AI because of memory, not chip speed, since a 128GB RAM kit went from $280 in May to over $2300 now, and I would say the thesis is quite good.

**Key points:**
- M1 Max: 400GB/s bandwidth, up to 64GB unified memory; M1 Ultra: 800GB/s, up to 128GB
- This year's M5 Pro Max still moves less data than the 2021 M1 Max; M5 Max less than the 2022 M1 Ultra
- A 128GB DDR kit cost $280 in May 2026 and over $2300 this month
- Used 16-inch 64GB M1 Max went from ~$900 last December to $1899 at a dealer now
- M1 Ultra resale is down 16% in three months since Apple restocked 128GB+ configs
- Newer RDMA clustering needs Thunderbolt 5, which every M1 chip lacks

**Details:** The whole argument is that these machines were fast memory with a processor bolted on, and this year memory became the expensive part. A Qwen 3 27B at 4-bit is a 16GB file, so on the M1 Max the ceiling is around 25 words per second, and 64GB holds it while 16GB does not. So capacity first, bandwidth second, chip generation a distant third. I like that framing, it beats every M5 versus M1 benchmark chart.

The bad news is in the caveats: prompt reading on the M1 is slow for all-day coding agents, and the resale value tracks Apple's configurator page, not anything heroic. A five-year-old machine also means a 2021 battery. Still, an M1 Ultra at $3900 against $2300 of loose RAM is not a weird number any more. So yeah, memory is the story.

For me this lands close to home, because the Hermes gateway runs on an M1 Air with only 16GB, which the video singles out as not the chip in question, which is fair.

**For my projects:** Nothing for my projects, it is a buying argument about hardware, not something I could run, so the job of sizing local models on the M1 Air behind llm-hub gets no tool out of it.

**Spark (agent-fleet):** models_frontend_benchmark could get a memory-budget run: list which local models actually fit and their words per second on the 16GB M1 Air behind llm-hub, so the video's 25 words per second ceiling stops being a guess

## 11. Alto - graphical cloud storage synchronization client - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2023/05/cloud-social-media-icon-with-crystal-3d-render-with-color-background.jpg)
**Project:** [alto](https://github.com/hwittenborn/alto)
**Source:** https://www.linuxlinks.com/alto-graphical-cloud-storage-synchronization-client/ · **Karakeep:** `gallqnizksmhdx711w0ynksy`

**In short:** Alto is a free graphical cloud sync client for Linux that talks to rclone remotes, successor to Celeste. It looks like a decent job and it syncs my Nextcloud out of the box.

**Key points:**
- Successor to Celeste, by Hunter Wittenborn, written in TypeScript
- Licence GPL v3.0
- Supports Google Drive, Dropbox, OneDrive, Proton Drive, Nextcloud, ownCloud and WebDAV
- Talks to rclone through its remote control API
- Uses .altoignore files with .gitignore-style patterns, synced between computers
- Two-way sync with conflict resolution: keep local, remote or both copies

**Details:** So the idea is simple: folders on your machine stay in sync with cloud storage, and a GNOME app lets you pick accounts and watch the transfers. The interesting bit is the engine, which keeps a record of previously synced files and compares the current local and remote state against it, so it can check for intervening changes before it overwrites or deletes anything. It also confirms before large-scale deletions and moves deleted local files to the trash, which is more care than some sync tools bother with.

Beyond the basics it has pause and resume per folder, background operation with autostart at login, desktop notifications for conflicts, and custom OAuth clients for Google Drive and Dropbox. Multiple accounts across providers run at the same time. I have not run it, so I cannot say if it is stable, but the design reads sensible, the checks-before-overwrite part especially. Worth a look.

**For my projects:**
- homelab-2nd: Use Alto on the desktop to sync Nextcloud files, sitting next to the current Nextcloud file setup with proper conflict handling

## 12. Someone Broke In Overnight. Let’s Find Out Who — DAY 1 TryHackMe 2026, by NetworkChuck
![](https://i.ytimg.com/vi/QabsECDD8ZM/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=QabsECDD8ZM · **Karakeep:** `nn6ug0kl83s4ixw5dk9iwptv`

**In short:** TryHackMe's free Advent of Cyber 2026 started, day one is a beginner Windows account compromise walkthrough narrated by NetworkChuck and it is fine fun but nothing I need.

**Key points:**
- TryHackMe runs Advent of Cyber from December 1 to 24, one free challenge per day, and a certificate if you finish every room by December 31.
- Day one is a forensics starter: user accounts, the administrators group, and Windows event IDs 4720 for account creation and 4624 for successful logons.
- The scenario has the intern Buzz leaving the default admin password unchanged, so the imposter account Betty Dangs gets created and disabled to win the flag.
- NetworkChuck claims $200,000 worth of prizes and pushes a day-one coupon code worth 30% off TryHackMe's annual subscription.
- It is beginner content by design, so the technical bar is roughly: read the event viewer, tick a disable box.

**Details:** It is the 2026 run of TryHackMe's Advent of Cyber, and NetworkChuck opens it with a phishing story where the whole town leaves for a paid December off, so McSkiddy's workstation gets visited overnight. The lesson underneath is basic Windows forensics: accounts, the administrators group, built-in administrator and guest accounts, and the event viewer with 4720 for created accounts and 4624 for logons. The answer chain ends with finding that the admin password is still the default and disabling Betty's account.
I would say it is a nice refresher but I already know where the bodies are buried. The default password bit is the real lesson: Buzz wrote 'change it after the holidays' in a to-do file and that is exactly how a box gets popped. In my homelab the equivalent is assuming a service that ships with a default credential is fine until January, and it is not.
There is $200,000 of prizes and a sales pitch for the subscription, so read it as marketing with a free story mode attached.

**For my projects:** Nothing for my projects, It is a beginner forensics course walkthrough, not software I could run, and none of my projects has a job for it.

**Spark (morning-brew):** The digest lint could grep each transcript for default-credential warnings and drop them into a homelab board task, so Day-of-Cyber style writeups feed homelab-2nd hardening tickets automatically

## 13. 🚨🚨 ADVENT OF CODE 🚨🚨, by The PrimeTime
![](https://i.ytimg.com/vi/ddnjbMyhgOM/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=ddnjbMyhgOM · **Karakeep:** `qqjrje5hx2rfmln3e6c73eg1`

**In short:** It is the Advent of Code announcement video from The PrimeTime, and the body was not available, so this is built from the title alone. I would say it is a bit thin to judge, but yeah, the puzzles are coming.

**Key points:**
- Advent of Code, the yearly December puzzle series, is announcing its new edition.
- The source is a YouTube video from The PrimeTime, so the news is second hand from a commentary channel.
- The video body could not be fetched, so dates, prices and any new features are unknown from this item.
- The only hard fact the title gives is the event itself and the siren emojis, which say nothing about what changed this year.

**Details:** This one is an announcement video, and the title screams about it with three siren emojis, so the message is basically: Advent of Code is coming, get excited. Beyond that I have nothing, because no text could be fetched and there are no candidate links either. So what I know is the event, the channel and the fact that Prime is making a video about it, which he does every year, and on top of that the puzzles themselves have a stable format: two parts per day, unlocked one after another, through December.

Is it worth watching? I would say only if you want the commentary around it, because the real thing is the puzzle site, and that part needs no introduction. As a digest item it is honestly a bit thin, but that is what the source supports, so I will not invent dates or prices for a video I could not hear. So yeah, that's that.

**For my projects:** Nothing for my projects, It is a puzzle event announcement, not software I could run, so no job in my projects lands on it.

**Spark (code-factory):** Run AoC as the December workload for the code factory: one puzzle per day, the PM writes the spec, the failing test is the puzzle example, and the merge is mine

## 14. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/openssl-4-1-1-is-out-as-a-security-patch-release-addressing-16-vulnerabilities · **Karakeep:** `lke9fofc66fb1tj666kzd9ur`

**In short:** OpenSSL 4.1.1 is out as the first security patch for the 4.1 series, fixing sixteen vulnerabilities, and it is the usual patch day chore: update the boxes and move on.

**Key points:**
- OpenSSL 4.1.1 fixes 16 vulnerabilities, the most severe rated only Moderate
- Largest cluster of fixes covers QUIC, including a use-after-free on retransmitted CRYPTO frames and unbounded memory retention for rejected streams
- Two fixes in the Encrypted Client Hello (ECH) implementation, including a server name verification bypass after HelloRetryRequest
- Three flaws patched in AES-GCM-SIV, plus DTLS 1.3 KeyUpdate issues carried over from the 4.1 release
- OpenSSL 4.0.4 and 3.6.6 also released today as security and bugfix point releases

**Details:** OpenSSL shipped 4.1.1 today, the first security patch for the 4.1 series, and it packs sixteen fixes into one release. The QUIC stack takes the biggest share, with unbounded reassembly, unbounded queues and memory that never gets freed, so the pattern is mostly resource exhaustion rather than fancy crypto breaks. The worst of the lot is only rated Moderate, which is a relief.

The ECH server name verification bypass is the one I would take seriously on an internet facing server, and there are also AES-GCM-SIV forgery issues and a use-after-free in PEM parsing. On top of that the 4.0 and 3.6 branches got point releases too, so the whole table got the same treatment.

None of this is news to act on in any clever way. Read the release notes, wait for the distro packages, and roll the cluster when they land.

**For my projects:** Nothing for my projects, it is a library patch that distro packages will deliver to the k3s nodes anyway, so nothing in my projects gets replaced or extended by picking it up.

**Spark (homelab-2nd):** a tiny host-watch check that notes the running OpenSSL version on each k3s worker and flags when a node lags behind the latest point release

## 15. Caveling-2-Mini: Half the Inkling Thinking, Twice as Fast, by Sam Witteveen
![](https://i.ytimg.com/vi/awkIEc8nmNs/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=awkIEc8nmNs · **Karakeep:** `o4bn14vggqv8qnpoum0j6gfz`

**In short:** A YC startup called Caveman fine-tuned Inkling 2 Mini so it thinks about 43% less with roughly the same accuracy, and it is a drop-in GGUF replacement. I would say worth a try for cheap local jobs, but not for the hard puzzles.

**Key points:**
- Caveman, a YC startup behind the 124,000 star caveman coding skill, released Caveling-2-Mini, a fine-tune of Thinking Machines' Inkling 2 Mini (26B parameters, 3.4 to 7.4B active).
- Only the 168 attention layers were retrained, the other 1,130 are byte for byte identical, via self-distillation plus preference training on 534 pairs of correct answers where one is shorter.
- Vendor claims average reasoning drops from about 10,450 to 6,510 tokens per prompt, and accuracy on nine benchmarks went slightly up, though seven were equal or lower and coding benchmarks took the biggest hit.
- The reviewer's own testing over 39 runs per model found 61% fewer output tokens, 18 out of 21 graded answers right versus Inkling's 19, at about twice the speed (roughly 500 tokens per second decode).
- Official GGUF builds run in llama.cpp and LM Studio; no Ollama, MLX or other quantisations yet, and an independent anti-loop LoRA on the base model appeared within a day.
- The original model card admits it gets stuck in reasoning loops, needing 161M output tokens versus a class median of 93M on Artificial Analysis.

**Details:** Caveman started with a prompt skill that tells coding agents to talk in short bursts, which claimed 65 to 75% token savings until JetBrains tested it on 86 real tasks and got about 8.5%, so now they turned fine-tuning into a YC company and baked the idea into the model itself. Instead of changing the output style, they retrained only the attention layers so the model takes shorter reasoning paths, using self-distillation for a first 20% cut and then preference pairs where both answers are correct but one is shorter.

The numbers hold up in testing: 61% fewer tokens, one lost graded answer out of 21, and tasks finished twice as fast at identical decode speed. On the fun demos it sometimes even wins, since Inkling's extra thinking produced a shader that never compiled. The catch is work that needs long self-checking, like the arc style grid puzzle, where the fine-tune answered in four seconds and got it wrong on all three seeds. Lower effort settings are also weaker.

Since most of the architecture is untouched and the recipe is public, quantised versions should spread quickly, but for now it is GGUF only in llama.cpp and LM Studio.

**For my projects:**
- homelab-2nd: Serve Caveling-2-Mini through llm-hub as a drop-in cheap reasoning tier for short agent tasks, since it keeps about 99% accuracy while using a lot less thinking time on the same hardware.
- agent-fleet: Use it on the M1 Air gateway as the fast draft model behind llm-hub for Hermes profiles, keeping long self-checking jobs on a model that thinks longer.

## 16. New Ways to Find, Start, and Join Communities on Threads, by Meta Newsroom
![](https://about.fb.com/wp-content/uploads/2026/12/Threads-is-Built-For-Communities_Header.jpg?w=1200)
**Source:** https://about.fb.com/news/2026/12/new-ways-to-find-start-and-join-communities-on-threads/ · **Karakeep:** `vaxtqs3l66gt90jtl04935ew`

**In short:** Meta adds community features to Threads: topic voting, community suggestions in For You and Search, members-only replies and trends. It is a hosted social platform announcement, so for my projects it is not worth it.

**Key points:**
- Meta launched ways to find, start and join communities on Threads, announced 1 December 2026.
- Any topic can be nominated and voted on to become a community.
- Communities on Threads grew more than fivefold since launch.
- Community Champions grew nearly 4x since launch, to 600+ champs.
- New features: community suggestions in For You and Search, members-only replies, community cards, trends, and live chat links.
- Features begin rolling out today.

**Details:** So Meta wants Threads to be the place where people gather. You can now nominate any topic, however niche, and if enough people vote for it, it becomes a community. Recommendations show up in For You and Search, and members-only replies keep the conversation inside the club. The numbers in the post are the kind I read as a sales slide: fivefold growth since launch, six hundred champions and many more to come. It is enterprise framing all the way down, celebrating engagement before anyone asked for a community vote mechanic.

There is not much under the hood for anyone running their own things. It is a hosted feature set on a platform I do not operate, with no API story mentioned and no export mentioned either. The voting-for-topics idea is mildly fun, and the pattern of nominate, vote, then rally support is one someone could steal for a self-hosted board, but Threads itself gives me nothing to run. No project line here, and I am at peace with that.

So yeah, that's that.

**For my projects:** Nothing for my projects, it is a hosted community feature set on Threads, nothing to self-host, and none of my projects wants a social platform in the middle.

**Spark (agent-fleet):** borrow the nominate-then-vote mechanic for Paperclip so the Hermes profiles could vote half-finished ideas on the Agent Fleet and Image Studio boards up to real work orders

## 17. AI Slop Is Wasting Open Source Developers’ Time - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2023/08/286-talk.jpg)
**Source:** https://www.linuxlinks.com/ai-slop-wasting-open-source-developers-time/ · **Karakeep:** `v25rnpthi1ms7lunxj7abp6v`

**In short:** A LinuxLinks column on AI-generated bug reports burning open source maintainers' time, sparked by the removal of the vme_user driver. Good rant and honestly correct, though it is commentary rather than something I could run.

**Key points:**
- Greg Kroah-Hartman asked Linus Torvalds to pull the vme_user staging driver, nearly 9,000 lines of code and documentation, on 2026-12-01 weekend
- The driver was unused, yet people pointed AI tools at it and reported supposed security holes
- Linux 7.4-rc5 includes revised security bug reporting guidelines with advice for anyone using AI to find bugs
- Author Scott Donaldson argues maintainers should close unverified AI reports and block repeat offenders
- His worry is not replacement: it is good developers quitting because the hobby turned unpleasant

**Details:** The story starts on the kernel mailing list and ends with a driver being deleted: nobody used vme_user, but that did not stop AI tools churning out security reports about it, so Kroah-Hartman scrapped the whole thing. Linux 7.4-rc5 now ships guidelines telling people to actually investigate a bug before reporting it, which is a slightly absurd place for the world's best developers to have landed.

The maths in the piece is fair: thirty seconds to generate a report, two hours of a volunteer's evening to dismiss it. And the author is right that a verified finding with a tested fix is a contribution, while a speculative security claim from a chatbot is basically noise with formatting. It is not software I could run, so nothing to deploy, but the verify-before-you-trust rule maps neatly onto how I already gate agent output.

So yeah, I nodded along more than I expected.

**For my projects:** Nothing for my projects, it is kernel mailing list commentary, not software I could run.

**Spark (code-factory):** a verify gate in the Verifier stage that flags agent-written bug reports lacking a failing test, so the factory never files speculative claims upstream

## 18. MediaCMS - self-hosted video and media platform - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/10/web-content-management-systems.jpg)
**Project:** [mediacms](https://github.com/mediacms-io/mediacms)
**Source:** https://www.linuxlinks.com/mediacms-self-hosted-video-media-platform/ · **Karakeep:** `lgp0hulrcmhhk5jvkicaob2z`

**In short:** MediaCMS is a self-hosted video and media portal with transcoding, HLS streaming and roles, and it looks like a proper piece of software, but it would fight my cluster for space.

**Key points:**
- Self-hosted media platform for video, audio, images and PDFs
- Free and open source, GNU Affero General Public License v3.0
- Written in Python and TypeScript, developed by Markos Gogoulos and contributors
- Transcodes to H.264, H.265 and VP9 and streams with HLS
- Integrates locally running Whisper for automatic transcription
- REST API with Swagger docs, SAML auth and a Moodle plugin

**Details:** MediaCMS is a full blown self-hosted video platform, so think your own private YouTube without the ads or the data harvesting. It handles transcoding into H.264, H.265 and VP9, streams with HLS, does subtitles and captions, and it integrates with locally running Whisper for transcription, which is a nice touch since I already run Speaches. Publishing workflows cover public, private, unlisted and custom states, and role based permissions decide who can watch what, so it works for both a public portal and a restricted library.

On features it does a quite good job, and the chunked resumable uploads are the kind of boring detail that actually matters for home internet. Initial feedback from the article is that it is a mature thing, not some weekend toy.

But, and it is a real but, this is a heavy Django plus workers plus transcoding stack, and the article does not mention a Kubernetes path or a backup story at all. In my book that means it does not go in without a fight, and honestly nothing in my setup needs a whole video portal. I would say it's not worth the fight right now.

**For my projects:** Nothing for my projects, a full video portal is not a job any of my projects has, since arr-stack covers media consumption and Nextcloud already holds files, so the heavy Django and transcoding stack would land with nowhere to go.

## 19. Better Stack launches Cloud, by Better Stack
![](https://i.ytimg.com/vi/Q1Qz23Yxjr8/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=Q1Qz23Yxjr8 · **Karakeep:** `c7mf20etdjw56kf8ez7qyvja`

**In short:** Better Stack launched a cloud provider, shared or dedicated servers, managed Kubernetes, Postgres and observability in one box. It sounds quite good on paper, but I did not try it, and a new host for my homelab is a bigger decision than a video can settle.

**Key points:**
- Cloud from Better Stack, live 2026-12-01, regions in US East, West and Europe
- Claims up to 10 times cheaper than AWS, first 5TB of egress free, then $0.005 per GB
- Runs on Dell enterprise servers in tier 3 data centres with redundant power and networking
- Managed Kubernetes with a free control plane, plus Postgres, ClickHouse and Valkey with point-in-time snapshots and automatic failover
- Deploys via web UI, CLI, Terraform or an MCP server, with agent-driven changes gated by approval
- Cloudflare integration for DDoS protection and automatic DNS, plus an AI SRE for production issues

**Details:** So Better Stack, the folks behind the monitoring and logging tools, now sells compute. The pitch is wholesale prices on enterprise hardware, up to 10 times cheaper than AWS, and the first 5TB of egress free, which that is generous compared to the usual bandwidth robbery. They say the servers are Dell boxes in tier 3 data centres with redundant network cards, ECC RAM and NVMe, so on paper it avoids the cheap-hardware trap.

You can deploy from a web UI, CLI, Terraform or an MCP server, and the whole thing is built to be driven by agents, with changes needing my explicit approval before execution. Managed Kubernetes is included with a free control plane, and there are Postgres, ClickHouse and Valkey with point-in-time snapshots and failover. Headless observability and an AI SRE are built in, plus a Cloudflare integration for DNS and DDoS.

My k3s cluster runs fine at home and I like owning the hardware, so moving production is a bummer of a thought. But as a cheaper place to test a restore or host a side service, it is worth a look. Initial feedback is that it is quick and probably good enough for small jobs.

**For my projects:**
- homelab-2nd: Use a Better Stack server as an off-site target to prove a CloudNativePG restore actually works, which closes the restore-proof gap my own cluster has. Would fit if it stays a maybe until the pricing and a real trial show it is cheaper than a second VPS, since ten-times-AWS claims need checking.

**Spark (agent-fleet):** the ops Hermes profile could use their MCP server plus the approval gate as a template, so agents can propose infra changes on my own cluster that wait for my sign-off before running

## 20. DPVS - high-performance layer 4 load balancer - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/09/office_worker_41.jpg)
**Project:** [dpvs](https://github.com/iqiyi/dpvs)
**Source:** https://www.linuxlinks.com/dpvs-high-performance-layer-4-load-balancer/ · **Karakeep:** `w31md3j9kd4xwda7gc87g4sa`

**In short:** DPVS is iQIYI's DPDK-based layer 4 load balancer, derived from LVS, and it is clearly built for datacentre scale rather than a three-worker homelab.

**Key points:**
- Made by iQIYI, derived from Linux Virtual Server, built on DPDK
- Processes packets in user space, bypassing the kernel networking stack
- Full NAT, DR, tunnelling and DNAT modes, plus NAT64 and SNAT
- Scheduling includes round robin, weighted least connections, Maglev and consistent hashing
- CLI via dpip and ipvsadm, REST API through dpvs-agent, Keepalived integration
- GPL v2, written in C, free and open source

**Details:** DPVS is a layer 4 load balancer from iQIYI, built on DPDK and derived from Linux Virtual Server. The pitch is that it handles packets in user space, so it skips the syscall and context switching overhead of a kernel-based balancer, which pays off at datacentre traffic levels. It has the full feature list: NAT, DR and tunnelling modes, NAT64 for IPv6 fronting IPv4 backends, Maglev and consistent hashing, TCP SYN proxy protection, health checks, and a REST API through dpvs-agent, with dpip and ipvsadm for the CLI.

It looks like a quite good job at what it targets, and the feature list is genuinely deep. But my k3s cluster fronts everything with Cloudflare Tunnels, so there is no bare-metal edge to balance in the first place, and the article only sketches the datacentre use case. I would say it is impressive and not for me.

**For my projects:**
- homelab-2nd: Sit DPVS in front of the public services as a self-hosted layer 4 balancer, replacing the Cloudflare Tunnel entry point with Maglev or consistent hashing across the three workers. Would fit if a bare-metal edge box to run it on, since the cluster fronts everything with Cloudflare Tunnels and there is nothing to balance.

**Spark (homelab-2nd):** A dpvs-agent client in the homelab-2nd repo that registers new Flux-deployed services into the balancer automatically, so a service going live gets an L4 backend without touching the CLI.

## 21. NeoNote Media Player - music and video player - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/11/3Z_music_instruments_ink_sim_09.jpg)
**Project:** [NeoNote-Media-Player](https://github.com/RembrandtZ4/NeoNote-Media-Player)
**Source:** https://www.linuxlinks.com/neonote-media-player-music-video-player/ · **Karakeep:** `eqc1ndc7uxydc3lh84c2efov`

**In short:** NeoNote is a free Python and PySide6 music and video player for Linux,GPLv3,inspired by Windows Media Player 12,with library management,Jellyfin sync and lots of eye candy. The review found it too broken to trust, and I would say not worth it, which is a bit of a bummer given the feature list.

**Key points:**
- Version 1.3.3, GPLv3, written in Python with PySide6, by developer RembrandtZ4.
- Ships as a Flatpak and an Arch install script on GitHub.
- Features gapless playback, ReplayGain, a 10-band equaliser, smart playlists and star ratings.
- Integrates Jellyfin for offline listening, plus LRCLIB lyrics and MusicBrainz metadata.
- The reviewer could not scan new music folders, got hangs on internet radio and broken dialogs.
- The developer is candid that Claude wrote much of the source code.

**Details:** The pitch is a familiar three-pane player, WMP12 style, with navigation, collection and playlist, plus customisable colours, blur and a mini player. On top of that it does DLNA, Chromecast and AirPlay streaming, internet radio, MPRIS, sleep timer with a fade-out and a full set of library maintenance tools for duplicates, missing artwork and incomplete tags. That is an unusually long list for a young project, so credit where it is due.

But the review is damning on the basics. Adding music and having it appear in the collection is the one thing such a player must do, and in the tests the folder scanner failed and a manual rescan did not work either. Settings dialogs displayed incorrectly and internet radio hung the thing. The reviewer found more bugs than he bothered to document, and says openly that with human-written code he would have reported them all on GitHub.

I would say the AI-written code is not the crime here, the untested release is. A music player written mostly by Claude shipping with a broken library scan is exactly the cheap-code trap, and yeah, I would take fewer features and a player that works. So yeah, an easy pass.

**For my projects:**
- homelab-2nd: Try NeoNote as a desktop Jellyfin client that plays from the arr-stack library, so it sits next to the media services without adding anything server-side. Would fit if the review says folder scanning, radio and dialogs are broken, so I would wait for a release where the library scan actually works.

**Spark (riffradar):** Borrow the smart playlist and ReplayGain idea for RiffRadar: build smart practice lists from my logged sessions that drill the keys and progressions I keep fumbling.

## 22. Linkat - educational Ubuntu-based Linux distribution - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/04/Linux-Distributions.png)
**Project:** [projectes.xtec.cat/linkat](https://projectes.xtec.cat/linkat)
**Source:** https://www.linuxlinks.com/linkat-educational-ubuntu-based-linux-distribution/ · **Karakeep:** `bbpd6hq3f9ncpf1h6zb5tsgw`

**In short:** Linkat is an Ubuntu-based educational distro from the Government of Catalonia, and it is a solid piece of regional public software that has nothing to do with anything I run.

**Key points:**
- Built by the Department of Education and Vocational Training of the Government of Catalonia
- Now based on Ubuntu LTS, originally derived from openSUSE
- Standard edition uses a customised Cinnamon desktop, lightweight edition is Lubuntu-based
- Ships a graphical utility that converts existing Ubuntu installs into Linkat
- Focus is Catalan localisation, so the point is language access, not new tech
- Fixed release model, x86_64 only, APT for package management

**Details:** So this is a government-maintained Ubuntu respin for Catalan schools, and honestly that is a good thing for whoever needs it. It bundles educational apps, office and multimedia tools, custom themes and its own package repositories, and you can even convert a plain Ubuntu install with a dedicated utility. It still sits on Ubuntu LTS security updates, so the base is not something exotic.

But for me it is a desktop distro with a regional education mission, and my machines are either headless k3s workers or a Mac doing image work. There is no job in my projects that this does, and I read about it rather than ran it, so the verdict is that it is fine and simply not mine. So yeah, that's that.

**For my projects:** Nothing for my projects, its job is a localised educational desktop for school PCs, and nothing in my projects runs desktops, my machines are headless k3s workers or Macs doing image work.

**Spark (homelab-2nd):** the convert-an-existing-install utility is a nice pattern: a small script that turns a plain Ubuntu box into a k3s worker with Flux pointed at homelab-2nd, so a spare machine joins the cluster in one run

## 23. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/kde-plasma-6-8-4-improves-support-for-hdr-games-intel-gpus-and-more · **Karakeep:** `knmm312wmn7flve6jij1wvws`

**In short:** KDE Plasma 6.8.4 is the fourth maintenance update to the Plasma 6.8 desktop series, out three weeks after 6.8.3, and it is a long list of crash fixes and UI polish. I only read the changelog, and my verdict is that it is the usual solid housekeeping, nothing for my servers.

**Key points:**
- KDE Project released Plasma 6.8.4 on December 1st 2026, the fourth maintenance update to the 6.8 series, three weeks after 6.8.3.
- KWin no longer crashes when a game like Elden Ring sends invalid HDR data, no longer freezes on an XWayland tooltip inside a container with a different hostname, and survives a GPU reset.
- KWin works around a kernel issue causing visual stutters on window open and close, and an Intel graphics driver bug that made screens flicker.
- Discover no longer crashes when trashing orphaned Flatpak data, no longer fails local package installs while PackageKit runs, and is fixed on RPM-OSTree distros like Fedora Kinoite and Bazzite.
- UI fixes include KRunner no longer flickering, panels deleting cleanly in edit mode, IPv6 showing correctly in the Networks widget, and Discord push-to-talk keys working again.
- Update comes through the stable repositories of your GNU/Linux distribution.

**Details:** This is a bugfix roll for the Plasma desktop, and the article reads like a wall of one-liner fixes, which is exactly what a maintenance release should be. The interesting bits are the KWin hardening: games sending invalid HDR data could take down the compositor, and there is a fix for frozen full-screen windows when tearing was allowed and atomic modesetting disabled. There is also a sleep regression fixed where the machine would not return to sleep after certain background network or Bluetooth activity, and a dimmed screen bug on wake. Beyond that it is polish: KRunner geometry, Discover Flatpak crash paths, correct IPv6 in the Networks widget, and controller button layouts.

Yeah, it is all sensible work and I would say the KDE team did a quite good job here, but it is desktop shell work on machines with screens, gamers and Intel GPUs. None of my projects run a Plasma desktop, the cluster is headless and the agent boxes do not render windows, so this stays on the reading pile. So yeah, that's that.

**For my projects:** Nothing for my projects, it is desktop shell software and no project of mine runs a Plasma desktop.

## 24. Linus Torvalds loses it over a 41,000-line Linux kernel ‘fix’ - then merges it anyway - ZDNET, by ZDNET
![](https://www.zdnet.com/wp-content/uploads/sites/3/image-2-1.png)
**Source:** https://www.zdnet.com/innovation/linus-torvalds-ai-code-rant-linux-kernel/ · **Karakeep:** `wpro6wnxcicygoqq76ptdp3v`

**In short:** Linus Torvalds roasted Theodore Ts'o for a late-RC pull request that bundled 41,204 lines of new AI-assisted tests into Linux 7.4-rc5, then merged it anyway with reservations. The lesson is process, not rage: fixes are fixes, new development goes in the merge window, so I would say it is worth stealing the rule.

**Key points:**
- The pull request for Linux 7.4-rc5 was 94 commits adding 41,204 lines across 68 files, sent during the release candidate phase where only bug fixes belong.
- The maintainer was Theodore Ts'o, ext4 maintainer and kernel developer since 1991, so this was a veteran, not a drive-by contributor.
- Torvalds told him to have his AI companion do new development and test cases on a separate branch for the merge window.
- Ts'o apologised, said the tests were already on a separate branch and offered to unpull, but Torvalds merged it despite serious reservations and some bad conflicts.
- Torvalds has said AI is a useful tool and now uses it himself to write kernel code, his complaint is about maintainers being overwhelmed with unnecessary AI-generated material.
- If it happens again, Torvalds says he would just ignore the pull.

**Details:** So an ext4 maintainer with thirty-plus years in the kernel sent a 94-commit pull labelled as fixes, and 41,197 of the insertions were new test cases written with AI help late in the RC window. Torvalds went loud about it: stop thinking you or AI never add bugs when you fix something, and that is exactly why release candidates exist. The bummer is that calling something a fix does not make it one.

Yeah, his position on AI itself is sane though. He is not mad at the tool, he uses it for kernel code himself, he is mad at the workload it dumps on maintainers. He merged it despite serious reservations and some bad conflicts, and said next time he would just ignore it, which I would call a fair warning.

The useful part for me is the shape of the mistake: a review gate that accepts a diff because most of it will never compile or run. That is the same trap my own merge stages can fall into, a big AI-generated pile inside a small-looking change.

**For my projects:** Nothing for my projects, the job here is a process lesson about review gates, not a runnable tool, so nothing in the projects can take it as code.

**Spark (code-factory):** teach the Verifier stage a size rule from the Torvalds rant: a change labelled as a fix that adds hundreds of lines of new tests gets flagged on the Factory Canary board before it reaches my merge

## 25. YouTube goes ad-free and self-hosted thanks to this GitHub project, by Notebookcheck
![](https://www.notebookcheck.net/fileadmin/Notebooks/News/_nc5/TubeHaus.jpg)
**Source:** https://www.notebookcheck.net/YouTube-goes-ad-free-and-self-hosted-thanks-to-this-GitHub-project.1463574.0.html · **Karakeep:** `g67go6efq168j8zxj4m9pyhq`

**In short:** TubeHaus is a self-hosted, single-container YouTube frontend that fetches streams without Google touching your devices. I would say it looks quite good on paper, and I read about its fallback tricks with interest. I did not try it.

**Key points:**
- Single Docker container for a home server, plus native-style apps for Android, Android TV, Windows, macOS, Linux and sideloading on iOS
- Dropped Invidious and PostgreSQL dependencies for a custom built-in YouTube engine
- Playback starts in roughly 0.16 seconds via YouTube's visionOS client, with a fallback to SABR streaming and a self-generated BotGuard token
- Routes outbound requests through Cloudflare WARP in proxy mode and rotates to a fresh WARP address if YouTube flags one
- Built-in SponsorBlock, DeArrow, dislike support restored, and live captions via AI transcription
- GitHub project, freshly updated, install instructions on the repo

**Details:** Most YouTube clients like FreeTube or NewPipe break whenever YouTube changes things, so TubeHaus tries a different path. It runs as one container with what the article calls built-in redundancies, meaning when the fast path fails it falls back to another method and keeps playing. To get past the bot wall it proxies through Cloudflare WARP and swaps addresses automatically, so no device ever talks to Google directly and no account is needed.
The numbers look pleasant on the slide, 0.16 seconds to start a stream, that is quick enough by any measure. The whole thing sounds a bit wonky in the long run though, because everything hinges on tricks YouTube can kill in one afternoon. I would say it is exactly the kind of thing worth having on a homelab, with the honest caveat that it may need babysitting.

**For my projects:**
- homelab-2nd: Run TubeHaus as a single container on the k3s cluster behind a Cloudflare Tunnel, sitting next to Karakeep so bookmarked YouTube videos open ad-free and account-free on the TV and in the browser.

**Spark (morning-brew):** Point the morning-brew fetch step at TubeHaus so Karakeep video bookmarks get streams without Google touching the pipeline machine, and Parakeet transcribes from there.

## 26. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/slax-linux-2026-12-released-with-saved-states-slax-status-indicator · **Karakeep:** `s5thy60ijr2xxxtj381huqtc`

**In short:** Slax Linux 2026.12 is a new monthly release of the portable Debian-based distro, adding Saved States, a tray status indicator and a much improved installer. For me it is a nice desktop toy and nothing more, so I would say it is not worth a slot in the homelab.

**Key points:**
- Slax Linux 2026.12 released on 1 December 2026, only a month after the 2026.11 revival, based on Debian.
- Saved States keeps four recent automatic states plus named ones, and restoring can carry over current session changes or not.
- A tray Status indicator shows where Slax runs, where changes are stored and how much drive room is left, with a startup indicator for disk versus RAM mode.
- Saved states can be opened directly in File Manager to copy single files out of them, which is a neat touch.
- The installer now works from the application menu against the running system, an ISO or a Slax folder, and verifies the source before writing.
- Broader boot compatibility with Ventoy and Hyper-V, and the network boot server now supports UEFI clients.

**Details:** Slax 2026.12 keeps the monthly drumbeat going after November's revival, so the project is clearly alive again. The headliner is Saved States, which lets you roll the whole running setup back to a saved point and, if you only want one file, open the state in the File Manager and copy it out. There is a tray indicator telling you where your changes live and whether Slax booted to disk or RAM, plus a repair dialog that boots to RAM, checks the drive and restarts into the saved setup only if the check passes. That last bit is the part I actually like, honestly a good pattern.

The rest is desktop polish: shared sidebar for File Manager and save dialogs, ISO images browsable directly, a workspace overview on Alt+F3, and an installer that shows the plan before writing. Yeah, all sensible stuff for a portable distro you boot off a stick. For my kind of setup, a live desktop distro has no job to do, so this one stays a read and move on item.

**For my projects:** Nothing for my projects, a portable live desktop distro, and none of my projects runs a desktop, so there is no service it would replace or extend.

## 27. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/the-last-supported-kernels-of-the-linux-5-x-series-have-reached-end-of-life · **Karakeep:** `yj5s4tcxy7s4mn312cqmzv4e`

**In short:** Linux 5.10 and 5.15, the last of the 5.x series, reached end of life today, with over two thousand unfixed CVEs each. Good push to check what my cluster actually runs on.

**Key points:**
- Linux 5.10.276 and 5.15.227 are the final releases, both published on 1 December 2026
- Greg Kroah-Hartman announced the EOL on the kernel mailing list
- 5.10 has 2366 unfixed vulnerable CVEs, 5.15 has 2264, and that only grows now
- Four LTS branches remain, all 6.x: 6.1, 6.6, 6.12 and 6.18
- First 7.x LTS kernel expected late this month or early 2027, likely 7.3
- 5.15 shipped Paragon's NTFS implementation and the ksmbd in-kernel SMB3 server

**Details:** This was announced by Greg Kroah-Hartman on the mailing list, and the wording is blunt: the branch should not be used, move to a newer one. The numbers make the point better than the announcement does, since 5.10.276 sits at 2366 unfixed vulnerable CVEs and 5.15.227 at 2264, and those only go up from here.

What is left is four long-term branches, all in the 6.x series, and a first 7.x LTS is expected soon, likely 7.3. So the ladder keeps moving, which is how it should be.

For me this is a housekeeping item, really. The k3s nodes on my homelab-2nd run whatever kernel the hosts booted with, and I have never pinned or checked that. It is exactly the kind of thing that drifts quietly until an audit or a CVE reminds you.

**For my projects:** Nothing for my projects, it is a kernel EOL announcement, not software I can run, so the only job it points at is checking the cluster hosts myself.

**Spark (homelab-2nd):** host-watch could report each node's kernel version and flag branch EOL by scraping kernelcove, so the drift shows up on the status page before a CVE does

## 28. FeinCMS - extensible Django content management system - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/10/web-content-management-systems.jpg)
**Project:** [feincms](https://github.com/feincms/feincms)
**Source:** https://www.linuxlinks.com/feincms-extensible-django-content-management-system/ · **Karakeep:** `m4d96b1q7tkvtd09x920so0a`

**In short:** FeinCMS is a developer-first CMS built on Django, BSD 3-Clause licensed, and I would say it is fine but none of my projects need a CMS.

**Key points:**
- Written in Python on top of Django, BSD 3-Clause licence
- Developed by FeinCMS contributors, free and open source
- Developers define content types and regions, editors use the Django admin
- Drag and drop content blocks, media library, date-based publishing, template tags
- Related alternatives listed: Wagtail, django CMS, Mezzanine, Plone

**Details:** FeinCMS takes a different approach from the usual website builders, because it is really a framework for structuring content rather than a page editor out of the box. You define the content types yourself as Django models and choose which page regions they can sit in, so a main column or a sidebar can carry different things on different sites. Editors then work through the Django admin with drag-and-drop blocks, a media library with captions and copyright fields, publication dates and page extensions for navigation and translations. It is a quite good job for developer-led sites, but it is exactly the opposite of a hosted or managed product.

**For my projects:** Nothing for my projects, a CMS job exists nowhere in my projects, as my sites are static builds like morning-brew and nothing runs a Django-backed content layer.

## 29. GitHub - StarTrail-org/PixelRAG: https://arxiv.org/abs/2606.28344. The end of web parsing. The beginning of scalable pixel-native search. link: https://pixelrag.ai/, by GitHub
![](https://opengraph.githubassets.com/169da7838babb0ea89391aab5942ca8bcd9f6ce31f1edd1c1c8f7a537b7d3b2b/StarTrail-org/PixelRAG)
**Project:** [arxiv.org](https://arxiv.org/abs/2606.28344), also [api.pixelrag.ai](https://api.pixelrag.ai/search), [api.pixelrag.ai](https://api.pixelrag.ai)
**Source:** https://github.com/StarTrail-org/PixelRAG · **Karakeep:** `hno4x2vic3dr8tq9xbynnfi0`

**In short:** PixelRAG is a Berkeley SkyLab project that renders pages and PDFs as screenshots and retrieves over the images, so tables and layout survive. I would say it's quite a good job, though the title is pure hype.

**Key points:**
- Official codebase for the paper 'PIXELRAG: Web Screenshots Beat Text for Retrieval-Augmented Generation', arXiv 2606.28344, from Berkeley Sky Computing Lab, BAIR and Berkeley NLP, Apache-2.0.
- Ships a pixelshot CLI to render pages to screenshot tiles plus a visual search index.
- A hosted API serves a pre-built index of 8.28M Wikipedia pages, no API key, and takes images as queries.
- 11.3k stars and 1k forks on GitHub.
- Also a Claude Code plugin, pixelbrowse, so Claude reads screenshots instead of raw HTML.
- Embedding is a LoRA-fine-tuned Qwen3-VL-Embedding-2B with adapters published on Hugging Face.

**Details:** So the idea is simple: parse pages as pixels, because HTML parsing throws away tables, charts and layout. The reader model sees the screenshot and can answer questions about the actual visual content. That is a real point, my firecrawl dumps lose the structure of every page worth remembering.

The bad news first: the headless Chrome build ships for linux-x64 only, containers run Chrome as root with the sandbox off, and reading the docs, the renderer should never point at untrusted pages. The hosted index is Wikipedia only and the demos run against it, so the self-hosted path wants a GPU and some work.

Verdict: the retrieval approach is solid and the Claude plugin is a nice touch, but 'the end of web parsing' is benchmark-slide talk. It is a search index, it wonky-parts included.

**For my projects:**
- homelab-2nd: Run the pixelshot renderer next to firecrawl so page dumps keep tables and layout, and let docs-mcp index screenshots instead of stripped HTML for the manuals. Would fit if the self-hosted search index wants a GPU and the hosted index is Wikipedia only, so my own pages would need my own index.

**Spark (agent-fleet):** docs-mcp could store rendered page screenshots of the manuals so the Hermes profiles answer from the actual tables and layout, with the LoRA'd Qwen3-VL embedding adapter doing the retrieval, which would make the answer step see what I see

## 30. 70+ blue teaming tools and resources, all in one repo, by Open-source Projects
![](https://opengraph.githubassets.com/1/a-poc/blueteam-tools)
**Project:** [BlueTeam-Tools](https://github.com/A-poc/BlueTeam-Tools)
**Source:** https://www.opensourceprojects.dev/post/blueteam-tools · **Karakeep:** `t4qq8j2rb1y00mz2gipi6trs`

**In short:** It's a curated GitHub repo with 70+ blue teaming tools and tips, so a reading list with structure, not software. I read about it, and I would say it's a solid bookmark and not much more for me.

**Key points:**
- Repo A-poc/BlueTeam-Tools collects 70+ defensive security tools and resources
- Sections include Blue Team Tips (five tips), Threat Hunting, Network Discovery (Nmap, Masscan, Shodan), Vulnerability Management (OpenVAS, Lynis), Security Monitoring (Sysmon, Kibana, parsedmarc)
- Organised as collapsible HTML details sections with one-line descriptions and back-links
- Same author also runs a RedTeam-Tools sibling repo
- Reference only: no build, no dependencies, MIT-style use unclear since the text doesn't state a licence

**Details:** So it's one README that gathers defensive security tools into collapsible sections, with a short line per tool and a tips section on top. The tips are the interesting bit, things like spotting cryptojacking through proxy logs or recovering scrubbed PDF metadata. It's honest about scope and admits some tools are not blue-team-specific. Nothing to install, so it's a map of the landscape rather than a product. For someone running a homelab without a real monitoring story it's a checklist to compare against. Verdict: quite good job as a list, but for me it's a pointer, not a tool.

**For my projects:** Nothing for my projects, it is a curated reading list of tools, not software I could run, and my projects have no job for a security map today.

**Spark (homelab-2nd):** turn the blue team tips into Paperclip tickets on the homelab board, one audit check per tip, like hunting for cryptojacking signs in my own proxy logs

## 31. SideInstaller installs SideStore and LiveContainer on-device, no PC needed, by Open-source Projects
![](https://opengraph.githubassets.com/1/frizzlem/sideinstaller)
**Project:** [SideInstaller](https://github.com/FrizzleM/SideInstaller)
**Source:** https://www.opensourceprojects.dev/post/sideinstaller · **Karakeep:** `jdjka0zfozwywfnqz4befiq7`

**In short:** SideInstaller is a free open-source iOS app that sets up SideStore and LiveContainer on the phone itself, so no Mac or PC is needed for pairing and provisioning. I would say it does the one job well, but the supply-chain warning is a real bummer and the OS requirements are narrow.

**Key points:**
- Installs SideStore and LiveContainer fully on-device, no computer involved
- Requires iOS 27+, or iOS 17.4+ with a pairing file made on a computer; from iOS 26.4 a remote pairing file works
- Installs via siboot: one command in rootshell with LocalDevVPN connected, needs Developer Mode and Wi-Fi
- README warns that forks can hide an Apple ID credential stealer; official sources are sideinstaller.net and FrizzleM/SideInstaller, and sideinstaller.com is flagged as likely malware
- Free and open source, needs your Apple account credentials, which the app claims not to collect

**Details:** Sideload on iOS normally means plugging the phone into a computer and running desktop tools for pairing, provisioning and installing. This app does all of that from the phone. You open it, follow a few steps, and you end up with working SideStore and LiveContainer. That took a whole category of guides and made them irrelevant, which is quite a good job for a young project.

The honest part is the threat model. Anyone can fork the code, add a credential stealer for your Apple ID, and ship it under the same name. A fake site already exists. So yeah, read the warnings and use only the official sources.

The requirements are quirky: iOS 27 or later for the easy path, and it is a one-command bootstrap through rootshell with LocalDevVPN connected. Initial feedback is that it works for one specific barrier, and nothing more.

**For my projects:** Nothing for my projects, It is an iOS on-device sideloading helper, and no job in my servers, repos or agent lanes needs sideload provisioning on a phone.

**Spark (agent-fleet):** Borrow the SideInstaller on-device bootstrap pattern for the Hermes profiles: a single one-command self-setup script that pairs a new agent profile to the gateway, Hindsight and its Mattermost door with no manual wiring, published as a skill file in the agent-fleet board

## 32. Turn an old Android phone into a PC stats and control panel, by Open-source Projects
![](https://opengraph.githubassets.com/1/ersinkoc/phonebox)
**Project:** [phonebox](https://github.com/ersinkoc/phonebox)
**Source:** https://www.opensourceprojects.dev/post/phonebox · **Karakeep:** `bp8zc9bputjofz4ceeuwwwu2`

**In short:** PhoneBox turns a spare Android phone into a live desk panel showing PC stats, media controls and even AI coding prompts, all local, no cloud, MIT. I would say it is a proper second life for a drawer phone, the editor looks like the real work though.

**Key points:**
- Two parts: an Android app and a desktop agent on .NET 10 for Windows, Linux and macOS, Android 5 and up.
- 142 widgets, 30 templates, multiple pages, visual editor with live preview in a browser.
- Talks over USB or Wi-Fi, no root, no account, no cloud service in the loop.
- Shows CPU, GPU, RAM, disk, network and process controls, plus quota tracking for Claude, Codex and Antigravity.
- Can answer permission prompts from the phone with Allow or Deny, and Always allow for OpenCode.
- MIT licensed, multiple phones with separate layouts supported, repo at [1].

**Details:** So PhoneBox gives an old Android phone a real job. The phone runs a full-screen panel app and a small desktop agent sits on the PC, and they talk over USB or Wi-Fi with nothing in the cloud. You build the pages yourself in a browser editor with 142 widgets and a live preview, so it is closer to composing a Grafana board than installing an app, and on top of that you get media and system controls through Control Deck.

The bit I find genuinely useful is the AI coding panel. It shows quotas, reset times and burn-rate forecasts for Claude Code, Codex and OpenCode, and it can surface permission prompts right on the phone, so you tap Allow from across the desk instead of alt-tabbing. Initial feedback is that this saves real context switching, if you trust a tap on a phone more than a terminal.

Honest caveat from the article: it is a two-part install and a visual editor to learn, so it rewards people who want to compose the panel. Yeah, and for a homelab it lands on Linux, which helps. So yeah, worth a look if a spare phone is in a drawer.

**For my projects:**
- code-factory: Run the desktop agent next to the factory checkout so permission prompts from the Tester and Builder stages can be allowed from a desk phone, alongside a quota panel for the models behind llm-hub

**Spark (agent-fleet):** Compose a PhoneBox page that mirrors the Star Office Lodge, with the four reporter feeds as widgets so the hermes and pi agents get a drawer-phone status screen

## 33. Let your LLM drive the Unity Editor through MCP, by Open-source Projects
![](https://opengraph.githubassets.com/1/coplaydev/unity-mcp)
**Project:** [unity-mcp](https://github.com/CoplayDev/unity-mcp)
**Source:** https://www.opensourceprojects.dev/post/unity-mcp-80 · **Karakeep:** `bgdft010exsffu8lvwg8ejve`

**In short:** MCP for Unity bridges LLM assistants into the Unity Editor with 50 tools for scenes, scripts, tests and builds, MIT and free, at v10.3.0. It looks like a solid bridge, but I have no Unity project, so I would say it's not worth it for me.

**Key points:**
- 50 focused MCP tool entrypoints covering assets, scenes, C# scripts, tests, profiling and builds
- Works with Claude, Codex, Cursor, VS Code, Windsurf, Cline and Gemini CLI, any MCP client
- Requires Unity 2021.3 LTS through 6.x plus Python 3.10+ via uv
- MIT licence, free, v10.3.0 in the README, install via git URL or openupm add com.coplaydev.unity-mcp
- Multi-instance routing and tool groups like vfx, animation, ui and testing keep sessions scoped

**Details:** MCP for Unity is an open source bridge from CoplayDev that lets an MCP client drive the Unity Editor. You add a Unity package, hit a configure window, and the server wires up the clients it finds, so setup is measured in minutes. The catalog goes past demo tricks: script editing with Roslyn validation, test runs, profiling and builds are all exposed, which suggests the maintainers have used it in anger. The honest caveat in the README is fair, it's a bridge, so what your model achieves depends on how well it uses the tools.

I read this and it's a quite good job at what it does, yeah. The problem is I have no game project. Nothing in my stack runs Unity, so fifty tools for an editor I never open is surface area with nowhere to land. If I ever revisit a Unity thing, I would point my local models at it through llm-hub, but that day is not today. So yeah.

**For my projects:** Nothing for my projects, it drives the Unity Editor, and no project of mine runs Unity, so the job has nowhere to land.

**Spark (code-factory):** a Unity-style MCP bridge pattern for the Osiris repo: tools that let a Builder agent drive the C# build, run tests and read the Roslyn diagnostics straight from the editor context

## 34. 1000+ OSINT services, collected from tweets since 2021 and still growing, by Open-source Projects
![](https://opengraph.githubassets.com/1/cipher387/osint_stuff_tool_collection)
**Project:** [osint_stuff_tool_collection](https://github.com/cipher387/osint_stuff_tool_collection)
**Source:** https://www.opensourceprojects.dev/post/osint-stuff-tool-collection · **Karakeep:** `evbqndx59fisz2cic0t1ayvo`

**In short:** A curated list of 1000+ OSINT services collected from tweets since 2021, with dead tools kept in but marked with a gravestone emoji. It is an honest reference, I would say worth a bookmark, and nothing more.

**Key points:**
- 1000+ OSINT services and techniques, gathered by @cyb_detective from their own tweets since the summer of 2021, plus community pull requests
- Organised as a single markdown document with a category jump table: Maps, Social Media, Domain/IP, Image Search, Cryptocurrencies, Messengers, Emails and more
- Nothing to install, it is a read and click reference, and the author admits many listed tools are already dead or unsupported
- Dead services get a gravestone emoji over time, though the author says they will never mark them all
- The README points to Consensus, a CLI with 7,900+ lookup modules from 19 projects for username, email and phone lookups, and to the Netlas Cookbook for automation

**Details:** The Cyber Detective's collection is a GitHub repo, not a product, and that is the honest part of it. The links came from real use, someone posting OSINT tricks since 2021, and the author openly says many of them rot and stop working yet still keeps them in, so you can use the names and descriptions to hunt for modern analogues. A category table at the top jumps you to geolocation, social media, domains or crypto tools fast, and some sections break down properly, the geolocation one even has aviation, maritime and railway subsections.

For me this is a lookup page, and I read about it rather than tried it. I can name an OSINT question where this would save an hour of SEO-baited searching, but no line of my projects does investigation work today, so it stays a bookmark. The Consensus CLI mentioned alongside is the part with actual shape to it. So yeah, that's that.

**For my projects:** Nothing for my projects, it is a lookup page of OSINT links, and no line of my projects does investigation work, so the job does not land anywhere it could sit.

## 35. AI Didn’t Break Encryption. Here’s What It Did, by Better Stack
![](https://i.ytimg.com/vi/tBnrv8sVezc/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=tBnrv8sVezc · **Karakeep:** `w1c18u9z5wjt1d83kiakkafe`

**In short:** Anthropic published four maths papers from an unreleased Claude model, and the rumour that AI cracked RSA 2048 is false. The result is a quantum algorithm the paper itself calls galactic, so to me it is a theory milestone and nothing to act on today.

**Key points:**
- Anthropic released four papers on lattice cryptography produced by an unreleased Claude model, paper one alone is over 238 pages, all on GitHub.
- The main result is a quantum algorithm that solves the noisy equations puzzle behind MLKEM faster in theory, but only at polynomial sizes far bigger than anyone uses.
- For the smallest MLKEM version, some lattices would need more than 2 to the power of 10,400 dimensions, and CIRG estimates even 2 to the power of 1,000 operations is far below its cost.
- A group of 21 cryptographers, the Cryptography Instant Review Group, published its own assessment and found no practical real world consequences for today's systems.
- CIRG recommends MLKEM 1024 over 768 where possible, hybrids like MLKEM with X25519 in OpenSSH, and crypto agility so algorithms can be swapped without a rewrite.
- NIST plans to phase out RSA and elliptic curves after 2030, and CIRG says to keep migrating to post quantum crypto now.

**Details:** So the big story this week was that an AI broke encryption, and it turns out it did nothing of the sort. What happened is Anthropic released four theoretical maths papers written by an unreleased Claude model, and the headline result is a quantum algorithm that attacks the maths behind MLKEM, the new post quantum standard. But there are catches, and they are big ones: it needs a quantum computer nobody has, and it only wins on enormous made up versions of the standard that nobody runs. The paper's own title calls the algorithm galactic, which in computer science means it wins on paper for inputs far too big to exist in practice.

**For my projects:** Nothing for my projects, the job here is theoretical cryptography research, and four lattice maths papers plus an advisory note are not software I could run anywhere in the cluster.

**Spark (homelab-2nd):** a small ops ticket on the homelab board to check which of my Cloudflare Tunnel and SOPS setups already do hybrid post quantum key exchange, and note MLKEM 1024 as a preference in the TLS settings where Cloudflare offers it

## 36. Tremotesf - remote graphical interface for Transmission - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/11/028-distribution-network.png)
**Project:** [tremotesf2](https://github.com/equeim/tremotesf2)
**Source:** https://www.linuxlinks.com/tremotesf-remote-graphical-interface-transmission/ · **Karakeep:** `rl97mq34b6o6hz7ry86dvmza`

**In short:** Tremotesf is a Qt desktop remote control for a Transmission daemon, GPL v3, by Alexey Rochev. It does the job well, it's just not the client my box runs.

**Key points:**
- Remote GUI for Transmission, connects to a running daemon, free and open source
- GPL v3.0, written in C++, developer Alexey Rochev, host [1]
- Runs cross platform on Linux, macOS and Windows
- Supports multiple saved servers, file selection, priorities, bandwidth limits and path mapping

**Details:** So this one is a desktop client for people who run Transmission on a headless server or a NAS, and it gives you a proper Qt interface instead of the daemon web UI. I read it as a quite good job: directory mapping turns server paths into local shares so you can open downloads straight from your file manager, the sidebar filters by labels, trackers and directories, and there is per-file priority selection and desktop notifications. Connections to multiple servers are saved, which is nice for a two box setup. My one gripe is that it is a desktop app, so there is nothing to self host, it just wants a screen. And my seedbox side runs qBittorrent anyway, so Transmission would have to arrive first. Initial feedback is that it is worth a bookmark if you ever swap, not worth a swap on its own.

**For my projects:**
- homelab-2nd: a Qt desktop remote for the torrent side of the arr-box, with server path mapping to my Nextcloud or OMV shares so finished downloads open straight in the file manager. Would fit if the arr-box runs qBittorrent, and Tremotesf only speaks to a Transmission daemon, so the client would have to be swapped first.

**Spark (homelab-2nd):** a small Qt remote for qBittorrent with the same saved-servers and path-mapping trick, so the arr-box gets a proper desktop client instead of the web UI

## 37. Don’t Buy a Skylight Calendar. Build This., by NetworkChuck
![](https://i.ytimg.com/vi/qiE3QlP8YDc/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=qiE3QlP8YDc · **Karakeep:** `e1o8g2z3txu3nvmebwnd1uy7`

**In short:** NetworkChuck builds his own Skylight Calendar from a Raspberry Pi 5, a Waveshare 27 inch touch screen and a ReSpeaker hat, with his Hermes assistant on a Proxmox VM as the voice brain. The touch screen worked first try, so the build is worth copying as a wall kiosk pattern.

**Key points:**
- Parts list: Raspberry Pi 5 as the brain, a Waveshare 27 inch capacitive touch monitor, a ReSpeaker mic and speaker hat, plus leftover mic and speaker from an earlier Home Assistant project.
- The capacitive touch interface worked with the Pi out of the box, no drivers or fiddling mentioned.
- He paid more than a Skylight Calendar would cost, mainly because of the Pi price, and says the point is full control.
- The assistant (Hermes, named Pat) runs on a Proxmox VM in his house, the Pi is only used to listen and talk, a thin client pattern.
- The dashboard is his own self hosted family portal for Bible reading, prayer, grocery lists and todos, and he says he will publish an open source starting point plus prompts in the video description.
- The speaker audio quality from the small hat speaker he calls terrible, but good enough for a voice loop.

**Details:** The idea is simple and good. A wall mounted screen, a small computer behind it, and the actual brain living on a server in the house. Chuck runs his family portal on the Pi display and keeps the Hermes assistant on Proxmox, so the kiosk only handles the mic, speaker and web view. That split makes the fragile part cheap and swappable, and the smart part lives where backups and monitoring make sense.

The voice setup is my favourite bit. He wired the ReSpeaker hat to the remote assistant, so the Pi is just a remote microphone for something like Speaches or Voicebox on my side. He even filmed his agent talking to Pat to test the loop, which is odd and fun, and it proves the whole chain works end to end.

The honest numbers: the build cost more than the Skylight Calendar he was replacing, and the audio is wonky. The screen and touch were the risky part, and those worked first time. I would say the pattern is worth stealing even if I skip most of the parts list.

**For my projects:**
- homelab-2nd: A Pi kiosk on the wall acting as a thin client: the ReSpeaker hat feeds the Hermes gateway, with Speaches and Voicebox on the cluster side doing the speech work the way NetworkChuck's Pat loop does. Would fit if I have no wall screen or ReSpeaker hat, so the hardware part is not on the shelf yet.

**Spark (agent-fleet):** A wall kiosk for the paperclip board that shows the agent runs live and lets me shout a work order at Hermes across the room, basically NetworkChuck's Pat but as my own dashboard

## 38. Post-quantum cryptography is still safe, by Cloudflare Blog
![](https://blog.cloudflare.com/_emdash/api/media/file/01M8QJXW0E4RW71HTFT8ACHWK7.01M8QJXWCS3RQB5EK0Y3PXPZKR.png)
**Source:** https://blog.cloudflare.com/pq-is-still-safe/ · **Karakeep:** `k2d4lftux6k6ln2m5zhbkyv0`

**In short:** Cloudflare responds to Anthropic's AI cryptanalysis results and says ML-KEM and ML-DSA are still safe. I read it as a decent, calm sanity check, and yeah, I agree with the read.

**Key points:**
- Written by Bas Westerbaan on the Cloudflare blog
- It reacts to Anthropic results that used AI to help with cryptanalysis of post-quantum cryptography
- Cloudflare states the Anthropic results do not indicate a fundamental flaw in ML-KEM or ML-DSA
- The claim is that standards carry deliberate security margins, so AI attacks shaving a bit off do not break them
- The framing is that AI changes how quickly we learn a cryptosystem's exact security level, not whether it is secure

**Details:** Anthropic published results where AI helped find structure in hard lattice problems, and the internet did its usual thing of declaring post-quantum cryptography dead. Cloudflare's answer is measured: the known attacks on ML-KEM and ML-DSA did not uncover a fundamental flaw, and the standards were chosen with margins exactly so that improved attacks eat into the buffer. I would say that is the right reading.

The one useful sentence in there is that AI does not change whether a system is secure, it changes how fast we find out its exact security level. That is a fair bit more honest than the benchmark slides Anthropic shipped, and on top of that it comes from the people who actually have to run ML-KEM in production, so their risk tolerance matters more than a press release.

It is a blog post about research, so nothing here is something I can deploy, and nothing in it changes how I run anything today.

So yeah, a good read, nothing actionable.

**For my projects:** Nothing for my projects, it is a research blog post about cryptography and not software I could run, so no job in my projects gets done by it.

## 39. postcss-selector-parser - CSS selector parser - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/11/018-css.png)
**Project:** [postcss-selector-parser](https://github.com/postcss/postcss-selector-parser)
**Source:** https://www.linuxlinks.com/postcss-selector-parser/ · **Karakeep:** `vdjifru3ndntjbdvt3in2p21`

**In short:** A JavaScript library that parses CSS selectors into an editable AST and rebuilds them, from the PostCSS contributors under MIT. Solid and boring in the good way, I would say it does its job well.

**Key points:**
- Parses CSS selector strings into an abstract syntax tree you can inspect, modify and serialise back
- Handles classes, IDs, attributes, pseudo-classes, combinators and CSS nesting syntax
- Preserves original whitespace and comments, with optional whitespace normalisation
- Configurable input-length and nesting-depth limits for processing untrusted selectors
- Works with PostCSS but does not require PostCSS as a dependency
- Written in JavaScript, MIT licence, developed by PostCSS contributors

**Details:** postcss-selector-parser takes a CSS selector string and turns it into an object tree, so each class, ID, pseudo-class and combinator is a node you can walk and change. Its selling point is that it preserves original whitespace and comments, so a round trip does not mangle the stylesheet, and it can escape characters that are invalid in CSS identifiers.

It also has depth and input-length limits for untrusted input, which is a sensible touch for a parser. I read about it, I have not wired it in anywhere. It is quite a good job at exactly one thing.

**For my projects:** Nothing for my projects, parsing and rewriting CSS selectors is a job no line of my projects does today.

**Spark (code-factory):** a lint stage skill whose check step parses selectors with postcss-selector-parser and rejects diffs that touch classes the UI tests depend on
