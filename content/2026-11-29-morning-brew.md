---
date: 2026-11-29
slug: 2026-11-29-morning-brew
tags: selfhosted, AI Assistant, Klacks, Staff Scheduling, Open Source, opensource, open-source, Self-Hosted, Kepubify, Kobo E-Readers, EPUB Conversion, KEPUB, Command-Line Utilities, Kodi
---

Morning Brew for 2026-11-29: 22 items written from 22 hoarded bookmarks and feeds, 0 dropped after a failed retry.

### RSS

## 1. This Self-hosted Tool Tackles Staff Scheduling for Small Businesses, by It's FOSS
![](https://itsfoss.com/content/images/2026/11/klacks-banner.png)
**Source:** https://itsfoss.com/klacks-overview/ · **Karakeep:** `nhyeu1l6j7ijxsy92fdbv7a7`

**In short:** Klacks is an open source staff scheduling app with a built-in natural language assistant; I would say it is not for me because none of my projects needs rostering.

**Key points:**
- Open source staff scheduling app for shift and field teams, made by Swiss developer Heribert Gasparoli after his wife's home care scheduling pain.
- Ships as a Docker install needing at least 8 GB RAM, 4 vCPU and free ports 80 and 443.
- Keeps data in PostgreSQL; cloud AI models get names and addresses swapped for placeholders, but postcodes, towns and free text still pass through.
- Licence moved to AGPL-3.0 in September after releases up to v1.0.35 under MIT, and payroll is left to other software.
- Young project with a public playground demo; updates run on their own and questions go to Discord.

**Details:** Klacks proposes schedules from availability and qualifications, with rule checks for short rest periods that warn by default or can block in an optional mode. Klacksy, the built-in assistant, takes typed or spoken requests and can run most actions without asking first, while sensitive ones like permission changes wait for confirmation. Mobile teams get route planning by car, bike or foot, and holidays and rules can be set per country, region and municipality. Cloud or local models are both supported, including DeepSeek, Gemini, ChatGPT and Claude. It needs a lot of RAM for a small app, and the project itself admits hosting and upkeep still cost money. There is no roster or shift-planning job in my projects for Klacks to replace.

**For my projects:** Nothing for my projects, Shift rostering for a small team, and none of my projects has that job.

## 2. Just a moment..., by link
![](https://www.phoronix.com/favicon.ico)
**Source:** https://www.phoronix.com/news/NVDRIVER-0.1 · **Karakeep:** `r869gd4y5nfzmm0e1bchrpnu`

**In short:** NVDRIVER 0.1 is listed on Phoronix, but the page did not load past its anti-bot screen, so I cannot say what it is or whether it is worth a look.

**Key points:**
- The only visible information is the title, NVDRIVER 0.1, and the Phoronix URL.
- No article body was fetched, so there are no version notes, changes, licence terms or benchmarks to report.
- I cannot tell from what loaded whether this is a driver, a tool, a library or a benchmark.

**Details:** I did not get past the interstitial, so I cannot describe it or judge it. The slug suggests a 0.1 release, but that is all I have. If it is a Linux NVIDIA driver or kernel module, it might matter for a GPU box, but my homelab notes do not list an NVIDIA or GPU service and my image work runs on the M1 Max. So for now it is a dead link for me. This time I can call it a day.

**For my projects:** Nothing for my projects, an NVIDIA driver or kernel module, but the page did not load and my homelab notes list no NVIDIA or GPU service.

## 3. kepubify - EPUB to Kobo EPUB converter - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2023/06/ebook-32385-2.jpg)
**Project:** [kepubify](https://github.com/pgaskin/kepubify)
**Source:** https://www.linuxlinks.com/kepubify-epub-kobo-epub-converter/ · **Karakeep:** `p8j1hxattsnxvhg1hz251sni`

**In short:** kepubify is a Go CLI that turns standard EPUBs into Kobo KEPUBs, fast and standalone. I would say it is a neat converter, but I have no ebook collection to feed it.

**Key points:**
- Converts standard EPUB files to Kobo EPUB (KEPUB) while keeping the original layout where possible.
- Batch converts individual files or whole directories, skips already converted books, and preserves directory structures.
- Runs on Linux, macOS and Windows, is written in Go, and is MIT licensed.
- Works without Calibre, with options for custom CSS, hyphenation, find and replace, and character encoding.
- Developer is Patrick Gaskin; the source is on GitHub.

**Details:** It is a small command line tool for people who keep their own ebook libraries and push books to a Kobo reader. It rewrites the EPUB internals for Kobo's reading engine while keeping the layout as much as it can. Batch mode, directory preservation, skipping done books, custom CSS, hyphenation toggles and find and replace are all there, plus workarounds for broken EPUBs. It is free and MIT licensed, and it does not need Calibre. I read the feature list and it looks thorough, the kind of tool you only need if you actually own a Kobo and a shelf of EPUBs. I do not, so it stays interesting but unused. So yeah, that's that.

**For my projects:** Nothing for my projects, EPUB-to-Kobo conversion for an ebook library; nothing in my projects runs an ebook collection or a Kobo reader, so there is no line for it to replace or extend.

## 4. Kodi still does things Plex and Jellyfin refuse to, and it’s why it’s on every TV I own, by XDA
![](https://static0.xdaimages.com/wordpress/wp-content/uploads/wm/2026/11/kodi-running-on-4k-tv.jpg?w=1600&h=900&fit=crop)
**Source:** https://www.xda-developers.com/kodi-still-does-things-plex-and-jellyfin-refuse-to-and-its-on-all-my-tvs/ · **Karakeep:** `dwsre54v0t8b8pgzvyc1er0l`

**In short:** Kodi is a media centre that puts a local library first, with granular playback and UI control that Plex and Jellyfin do not offer. I would say it is a strong TV front end, but not something I would deploy as a cluster service.

**Key points:**
- Kodi puts the local library first, with widgets and a customisable home screen for recent items, collections and genres.
- Subtitle timing can be adjusted while playback is running, with no restart needed.
- Audio controls include track switching, multichannel handling and a Center Mix Level for surround-to-stereo downmixing.
- The interface, artwork, views, metadata and navigation can be rearranged or removed.
- It can work with a Jellyfin server, leaving metadata, users and remote access to Jellyfin.
- The article notes Kodi has enough settings to overwhelm power users.

**Details:** Kodi is a media centre that puts the local library first, with widgets, recent items and a home screen you can rearrange. It also keeps practical playback tools close at hand: subtitle timing offsets while a film is playing, audio track switching, multichannel handling and a Center Mix Level for surround-to-stereo downmixing. On top of that you can change artwork, views, metadata and navigation rather than accepting a fixed layout. The piece also notes it can sit behind a Jellyfin server, so Jellyfin handles metadata, users and remote access while Kodi stays the TV front end. I would say that is the sensible split. The downside is the sprawl: lots of settings, and it is not the prettiest player around. For a big local library it sounds like a good client, but it is still a TV app rather than a service I would run in my cluster.

**For my projects:** Nothing for my projects, a TV media front end for a local library; nothing I run plays or serves media, so it has no service to replace.

## 5. 9 Best Free and Open Source Terminal-Based Markdown Viewers - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/09/Markdown-logo.png)
**Source:** https://www.linuxlinks.com/best-free-open-source-terminal-based-markdown-viewers/ · **Karakeep:** `qfp9ew9o4wpxbpu9a1ff4sk2`

**In short:** Nine free terminal Markdown viewers, from Glow to Hike, with syntax highlighting, navigation, search and inline images in mdfried's case. I would say it is a useful menu, but nothing here lands in my projects.

**Key points:**
- Nine viewers are listed: Glow, mdless, Leaf, MARKTerm, treemd, mdfried, MD-TUI, mdterm and Hike.
- All are free and open source Linux terminal tools.
- Features mentioned include syntax highlighting, interactive navigation, searching, themes and tables of contents.
- mdfried adds inline image support and treemd uses a tree-based interface.
- The article gives no versions, prices, licences beyond open source, or benchmarks.

**Details:** LinuxLinks rounds up nine terminal Markdown viewers for Linux: Glow, mdless, Leaf, MARKTerm, treemd, mdfried, MD-TUI, mdterm and Hike. The pitch is formatted Markdown without a GUI, with syntax highlighting, navigation, search, themes and tables of contents, plus inline images in mdfried and a tree view in treemd. Unfortunately it reads like a short list rather than a comparison, so render quality, speed and keyboard handling are not really tested. I would say it is handy as a menu, and Glow is the name I already recognise, but the rest blur together. For my own use, docs-mcp already covers reading the manuals, so this is browsing rather than a gap I need to close.

**For my projects:** Nothing for my projects, a terminal Markdown viewer for browsing docs, which docs-mcp already covers by reading the manuals.

**Projects:**
- [Glow](https://github.com/charmbracelet/glow): Render markdown on the CLI, with pizzazz! 💅🏻. Contribute to charmbracelet/glow development by creating an account on GitHub.
- [mdless](https://github.com/ttscoff/mdless)
- [Leaf](https://github.com/rivolink/leaf): Terminal Markdown previewer — GUI-like experience. - RivoLink/leaf.
- [MARKTerm](https://github.com/ralsina/markterm): Contribute to ralsina/markterm development by creating an account on GitHub.
- [treemd](https://github.com/epistates/treemd): A (TUI/CLI) markdown navigator with tree-based structural navigation. - Epistates/treemd.
- [mdfried](https://github.com/benjajaja/mdfried): A markdown viewer for the terminal that renders images and Big Headers™ - benjajaja/mdfried.
- [MD-TUI](https://github.com/henriklovhaug/md-tui): Markdown renderer in the terminal. Contribute to henriklovhaug/md-tui development by creating an account on GitHub.
- [mdterm](https://github.com/bahdotsh/mdterm): A terminal-based Markdown browser. Contribute to bahdotsh/mdterm development by creating an account on GitHub.
- [Hike](https://github.com/davep/hike): A Markdown browser for the terminal. Contribute to davep/hike development by creating an account on GitHub.

## 6. rust-cssparser - CSS syntax parser - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/11/025-css.png)
**Project:** [rust-cssparser](https://github.com/servo/rust-cssparser)
**Source:** https://www.linuxlinks.com/rust-cssparser-css-syntax-parser/ · **Karakeep:** `hawti5s26exqgctc54c0as6f`

**In short:** rust-cssparser is Servo's Rust library for the CSS Syntax spec, covering tokenisation through rules and declarations; I would say it is a solid foundation for a stylesheet processor, but it has no job in my projects.

**Key points:**
- Library implementing the CSS Syntax specification, written in Rust.
- Developer: Servo Project contributors; licence: Mozilla Public License v2.0.
- Handles tokenisation, component values, qualified rules, at-rules, declarations, An+B expressions and colour parsing utilities.
- Leaves interpretation of individual properties and selectors to the application.
- Includes a streaming parser interface that does not require a complete stylesheet tree.
- Candidate link 1 points to github.com/servo/rust-cssparser.

**Details:** It is the lower-level half of CSS parsing: tokens, component values, rules and declarations, with source positions and parser state for backtracking. That is useful for browser engines and CSS tooling, and the streaming interface means it can process input without building a full tree. I read about it, I did not run it, so I can only judge the shape: it looks like a serious, focused primitive rather than a ready tool. The downside for me is that it is a dependency, not an application, and nothing I run parses or transforms stylesheets. So it stays off my list unless I start writing a CSS tool.

**For my projects:** Nothing for my projects, CSS stylesheet parsing and transformation, and nothing in my projects parses or transforms stylesheets.

## 7. Attention Required! | Cloudflare, by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/marknote-1-7-wysiwyg-note-taking-app-brings-a-revamped-rich-text-editor · **Karakeep:** `k7gkpcy73u7b2nu24vn4xtut`

**In short:** Marknote 1.7 is a KDE Kirigami WYSIWYG markdown note-taking app with a rewritten block editor and Mermaid rendering; I would say it looks nice but has no place in my homelab.

**Key points:**
- Open-source WYSIWYG markdown note app built with KDE Kirigami, saving rich text notes as Markdown in Documents.
- 1.7 rewrites the editor as a block editor, replacing the QTextDocument approach, with md4qt parsing and full Markdown nesting.
- Tables get better controls and a highlighted header row; code blocks get syntax highlighting and a copy button.
- Mermaid diagrams render inside code blocks through the Pele engine.
- Available as a Flatpak from Flathub, from distro repos, or from source.

**Details:** Marknote 1.7 is a desktop note-taking app from Mathis Brüchert, announced 29 November 2026. It organises markdown files into notebooks, saves rich text notes as Markdown in Documents, and lets you personalise notebooks with icons and accent colours. The big change in 1.7 is the editor: it is now a block editor instead of the old QTextDocument approach, powered by KDE's md4qt parser, with syntax highlighting while editing and full Markdown nesting. Tables got better controls and a highlighted header row, code blocks gained syntax highlighting and a copy button, and Mermaid diagrams render inside code blocks through the Pele engine. There are also ToC, subfolder and appearance tweaks, plus bug fixes. It is a Flatpak, so it is easy to try on a Linux desktop, but it is not a server app and nothing in my homelab has a note-taking slot for it.

**For my projects:** Nothing for my projects, desktop markdown note-taking has no slot in my homelab, which runs server apps only and has no note service.

## 8. mdterm - interactive terminal Markdown viewer - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/09/Markdown-logo.png)
**Project:** [mdterm](https://github.com/bahdotsh/mdterm)
**Source:** https://www.linuxlinks.com/mdterm-interactive-terminal-markdown-viewer/ · **Karakeep:** `qcefyy42gd4tmanr9suawwa6`

**In short:** mdterm is a Rust terminal Markdown viewer with a very full feature list; I would say it looks capable, but I have no slot for another Markdown reader.

**Key points:**
- Free and open source under the MIT licence, written in Rust by Gokul.
- Interactive TUI plus non-interactive rendering to stdout for piping into other commands.
- Renders headings, tables, lists, code with syntect highlighting, Mermaid flowcharts and LaTeX as Unicode.
- Search, TOC, fuzzy heading search, section jumps, link navigation, clipboard copy and HTML export.
- Runs on Linux, macOS and Windows, and can read from stdin.
- Twenty three key features listed, which that's a lot for a Markdown viewer.

**Details:** mdterm is a terminal-based Markdown viewer from Gokul, written in Rust and released under the MIT licence. It renders the usual document parts plus syntax highlighted code, interactive task checkboxes, inline images with a Unicode half-block fallback, Mermaid flowcharts as box drawing, and LaTeX as Unicode. It also has document search with regular expressions, an interactive table of contents with fuzzy heading search, section jumps, link navigation with history, OSC 8 clickable links, clipboard copying, presentation mode, multiple documents, HTML export, a structured JSON viewer, themes, line numbers, responsive wrapping and TOML preferences. It can render non-interactively to stdout and watch a file for external edits. I read about it rather than running it, so I cannot say how smooth the TUI feels, but the feature list is very full. I would say it is a quite good job for a terminal reader, yet another viewer is not worth adding when the source already lists a pile of alternatives.

**For my projects:** Nothing for my projects, Terminal Markdown viewing is not a job any project has; docs-mcp indexes manuals and Opengist hosts gists, so a TUI reader has nothing to replace.

## 9. Perfection Is The Enemy Of Good, by Brodie Robertson
![](https://i.ytimg.com/vi/WFfq3eBzWgQ/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=WFfq3eBzWgQ · **Karakeep:** `fz8gj1jhm30r287uvp7kf3ik`

**In short:** Brodie Robertson uses Discord's Linux overlay as the case study for GNOME refusing WLR Layer Shell, and argues that waiting for a perfect protocol just sends users elsewhere. I would say the point lands, even if the drama is exhausting.

**Key points:**
- Discord's Linux overlay, tied to the Rust client, relies on the WLR Layer Shell protocol.
- Mutter, the GNOME compositor, does not support WLR Layer Shell; Cage and Weston also lack it.
- GNOME closed Layer Shell requests going back to 2019 and points users to Shell extensions instead.
- Brodie notes that DRM leasing is now supported by GNOME, while Valve's docs still tell GNOME users to install KDE Plasma.
- His main argument is that a working protocol already exists, so holding out for a perfect one just pushes users away.

**Details:** Brodie frames this as a Wayland protocol problem more than a Discord problem. Discord is probably the largest application using WLR Layer Shell, and GNOME's position is that the protocol is meant for building compositors, not for app overlays. GNOME developers say Discord should communicate its UX and that a proper API could be designed, and they point to extensions for custom panels, lock screens and notification UIs.

He also brings in older fights, including VR and DRM leasing, where GNOME resisted an approach that other desktops and Valve had already adopted. His conclusion is blunt: sometimes the existing solution is good enough, and if you wait years for a perfect one, people will just go around you. For now that means Layer Shell works on most desktops, but not on GNOME.

**For my projects:** Nothing for my projects, it is commentary about desktop protocol politics rather than software I could run, so no project line has that job.

## 10. Uncensored AI Just Got Archived. Save These Tonight (Heretic AI), by Kai
![](https://i.ytimg.com/vi/wpla6WXxUbY/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=wpla6WXxUbY · **Karakeep:** `s6yzmb2en67vtiwpi0wzj9v8`

**In short:** Heretic, the tool that automates removing refusal directions from open models, is now archived and read-only. I would say the panic is overblown, but the maintenance gap is real.

**Key points:**
- Heretic has 43,765 GitHub stars and 5,814 forks, and the repository is now read-only.
- Maintainer Philip Emmanuel Wideman, Pew, posted a farewell with no named successor and no handoff plan.
- Version 2.1, released 8 November, is still installable from PyPI and had about 18,700 downloads in the last month.
- By default it runs 200 trials across a model's layers and takes about 30 to 40 minutes on an RTX 3090 for a 4B model.
- Obliteratus, an AGPL alternative, has 9,760 stars; Abliterix has 304 stars; six new Heretic forks have no stars yet.
- The base models remain on Hugging Face, so the weights are not going anywhere.

**Details:** Heretic is not a model, it is the tool that automates abliteration. It feeds a model a few hundred refused and answered requests, records what happens inside each layer, subtracts the averages to get a refusal direction, then edits the weights so the model cannot move along that direction. By default it runs 200 trials at different edit strengths and keeps the best balance between fewer refusals and the smallest drift from the original personality.

Archived means frozen, not deleted. The repo is read-only, but we can still clone it and install version 2.1, and every model already on Hugging Face stays put. What we lose is the maintainer saying yes to new architecture fixes. Heretic finds the parts it can edit by name from a list in its code, so every new model family needs a human to add a line, and when none match it stops with 'No modifiable modules found in layer'. Six such fixes from five contributors landed roughly every six or seven weeks this year, all merged by Pew.

The practical advice is to hash the model you actually use, save its chat template, freeze two working environments and grab the base model you edit. Run the Grimoire command as a bonus, not as the whole plan. So yeah, the files are fine, the next model is the problem.

**For my projects:**
- homelab-2nd: Sit next to llm-hub and gpu-embedding on Ollama as a model-prep step that produces uncensored variants of the open models I serve. Would fit if the repository is archived with no named successor, so new model families still need a manual module-name fix and there is no upstream support.

## 11. Attention Required! | Cloudflare, by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/9to5linux-weekly-roundup-november-29th-2026 · **Karakeep:** `dzm2cy3iiwzm1m5onnwxnxzm`

**In short:** This is the 320th 9to5Linux weekly roundup, a list of distro and package releases for the week ending 29 November 2026. I would say it is useful as a skim, not a tool I would run.

**Key points:**
- 320th installment of the 9to5Linux Weekly Roundup, for the week ending 29 November 2026.
- New distro releases include Pop!_OS 26.04 LTS, CachyOS's November ISO, KaOS 2026.11, Clonezilla Live 3.3.5 and NixOS 26.11.
- Software releases listed include Firefox 161, Thunderbird 161, Qt Creator 21, Proton 11.0-3, Lutris 0.5.23, digiKam 9.2, PipeWire 1.6.12 and DXVK 3.2.
- The apps list also names Docker 29.10.1, nginx 1.30.8, qBittorrent 5.3.1 and Linux kernel 7.3.6.
- Coming next week: KDE Plasma 6.8.4, a new Arch Linux ISO, GNOME 51.2 and GNOME 50.7.

**Details:** The page is a roundup, not a project. It collects distro and package release notes from the week, with links out to each story. I read it as a way to spot version bumps that might touch my homelab, like Docker, nginx or qBittorrent, but it does not test or install anything. The useful part is the short list of upcoming releases at the end. There is no installable software here, so there is nothing to adopt from it. I would say it is worth a skim when I am checking for updates, and not worth it as a feed I depend on.

**For my projects:** Nothing for my projects, It collects distro and package release notes, and none of my projects has a job for ingesting release news.

## 12. ZapFast - native WhatsApp client - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/07/008-chat.png)
**Project:** [zapfast](https://github.com/crmne/zapfast)
**Source:** https://www.linuxlinks.com/zapfast-native-whatsapp-client/ · **Karakeep:** `j4a61frrwb0zqqyw5g9bv7oq`

**In short:** ZapFast is a native Rust desktop client for WhatsApp, built on whatsapp-rust and egui rather than a browser. I would say it is interesting as software and not worth the account risk for me.

**Key points:**
- Native desktop client with no browser engine; uses whatsapp-rust and egui/Fastframe.
- Connects as a companion device; sessions and conversations persist offline.
- No telemetry and no developer-operated backend; MIT licensed.
- Unofficial client, so WhatsApp can suspend the account.
- Cross-platform on Linux, macOS and Windows; developer is Carmine Paolino.

**Details:** ZapFast is a lightweight native desktop client for WhatsApp, written in Rust by Carmine Paolino under the MIT licence. It talks to WhatsApp through the whatsapp-rust protocol library and draws its own interface with egui and Fastframe, instead of wrapping WhatsApp Web in a browser. It links an existing account as a companion device, keeps the session between restarts and leaves older conversations available when the phone is offline. It has no telemetry and no developer-operated backend. The feature list is broad: QR or phone number linking, formatted text, replies, reactions, forwards, edits and deletes, images, documents, stickers, GIFs, polls and voice messages, inline media playback, multiple accounts with separate storage, SQLCipher encrypted archives, OS keyring keys, older message fetch, export to text or ZIP, starred and archived items, notifications, tray, shortcuts, passcode locks and themes. The catch is that it is unofficial, so account suspension is a real risk. I read about it, I did not run it.

**For my projects:** Nothing for my projects, WhatsApp messaging is not a job any of my projects has; neither the homelab nor the agent fleet uses WhatsApp as a front door.

## 13. SenseNova Loop-9B: The In-Between Looped Model, by Sam Witteveen
![](https://i.ytimg.com/vi/UauJ9ELI0xQ/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=UauJ9ELI0xQ · **Karakeep:** `rmo5q8rvevdbmd51i2niexan`

**In short:** SenseNova Loop-9B is SenseTime's dense 9B looped model that fits in about 6 GB at 4-bit, but in Sam's demos it repeats and stalls on hard prompts, so I would say it is not worth it for my agents yet.

**Key points:**
- SenseTime, Apache 2.0, full release 17 November, preview about two and a half weeks earlier.
- Dense 9B model that started from Qwen 3.5 9B, with text and image input and a thinking mode you can switch on or off.
- 32 layers, with layers 4 to 27 run twice, giving 56 layers of work per token; uses manifold constrained hyperconnections from DeepSeek.
- 4-bit weights are about 6 GB, AWQ about 4.9 GB, 64k context in about 9 GB with a 4-bit KV cache, and 256k context overall.
- Preview to final benchmark jumps: Gaia 38 to 70, Automation Bench 14 to 37, Terminal Bench about 40 to 60.
- In the demos, Qwen 3.5 9B and Inkling 2 Mini at three and five loops passed the graded prompts, while SenseNova missed one and got stuck repeating a sentence on three of four web prompts.

**Details:** SenseNova Loop-9B is SenseTime's dense 9B model that loops its middle 24 layers twice, so each token does 56 layers of work. It is Apache 2.0, started from Qwen 3.5 9B, takes text and images, and has a thinking mode you can switch off. The 4-bit weights are about 6 GB, the AWQ is about 4.9 GB, and SenseTime says 64k context fits in about 9 GB with a 4-bit KV cache, so an 8 GB card is tight and 12 GB is comfortable. That is the good part: it is a model I could actually run on a small card.

The bad part is the demos. On graded prompts, Qwen 3.5 9B and Inkling 2 Mini at three and five loops got everything right, while SenseNova missed one. On the Van Gogh animation prompt it got stuck repeating the same sentence about a thousand times and produced 65,000 tokens, and that happened on three of four web prompts. Even when it finished, the page took two and a half minutes against Quen's twenty seconds. So it can think less sometimes, but the loop is not stable enough for me. I would say it is a cool proof of concept, not a model I would put behind an agent. Still missing NVFP4 and Unsloth dynamic quants, and the GGUFs may need a llama.cpp fork.

**For my projects:**
- homelab-2nd: Sit SenseNova next to llm-hub and freellmapi as another small local backend, once a stable GGUF path exists. Would fit if stable enough not to repeat and stall on hard prompts, plus a usable GGUF/quant path.

**Spark (agent-fleet):** models_frontend_benchmark could add SenseNova Loop-9B to the local model frontend benchmark.

## 14. BookOrbit - ebook and audiobook library - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2023/06/ebook-32385-2.jpg)
**Project:** [bookorbit](https://github.com/bookorbit/bookorbit)
**Source:** https://www.linuxlinks.com/bookorbit-ebook-audiobook-library/ · **Karakeep:** `n26lhasdrcuszofq6g3lr7eb`

**In short:** BookOrbit is a self-hosted ebook, PDF, audiobook and comic library with web readers and device sync. I would say it looks like a quite good job, but I have no service for it to replace.

**Key points:**
- Self-hosted digital library and reading platform for ebooks, PDFs, audiobooks and comics.
- Integrated readers for EPUB, KEPUB, MOBI, AZW3, FB2, PDF, CBZ, CBR, CB7 and audiobook formats.
- Syncs reading progress and annotations with Kobo devices and KOReader.
- Pulls metadata from Google Books, Open Library, Hardcover, Audible and ComicVine.
- Multi-user, with OIDC login through Authentik, Keycloak or Authelia, plus OPDS and Send-to-Kindle.
- AGPL v3, written in TypeScript, by neon and contributors.

**Details:** BookOrbit is a self-hosted digital library and reading platform for ebooks, PDFs, audiobooks and comics, from neon and contributors, under the AGPL v3. It keeps the library and its data under the user's control, with integrated readers in the browser, multiple libraries, smart collections, highlights, annotations and reading statistics. It syncs progress with Kobo devices and KOReader, imports books from a monitored folder, and pulls metadata from several providers. There is also an iPhone companion app with offline reading and Apple Watch support. I read about this, I did not run it. On paper it is a quite good job, and the OIDC login is a nice touch. The bit I would want to see first is the backup and Kubernetes story, because a library I cannot restore is not much use to me. So yeah, that's that.

**For my projects:** Nothing for my projects, No ebook or audiobook library runs in my homelab; Nextcloud stores files and photos, not a reading platform.

## 15. MD-TUI - terminal-based Markdown viewer - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/09/Markdown-logo.png)
**Project:** [md-tui](https://github.com/henriklovhaug/md-tui)
**Source:** https://www.linuxlinks.com/md-tui-terminal-based-markdown-viewer/ · **Karakeep:** `ixoajah9w8ozsimj3tsy4ruo`

**In short:** MD-TUI is a Rust terminal Markdown viewer with wiki links, search, themes and AGPLv3 licensing; I would say it looks useful for local docs, but I do not have a place for it.

**Key points:**
- Keyboard-driven navigation with Vim-inspired shortcuts.
- Hierarchical file browser with configurable sorting and optional file metadata.
- Internal and external hyperlinks, plus previewing link destinations.
- Interactive search, a heading navigator and syntax highlighting for code blocks.
- Inline images on compatible terminals, plus light, dark, warm light and high contrast themes.
- Written in Rust, licensed AGPLv3, runs on Linux, macOS and Windows.

**Details:** I have not run it, so this is from the LinuxLinks listing. MD-TUI is aimed at reading documentation and interconnected Markdown collections without leaving the terminal, and it can open one file or recursively discover files in a directory. It supports conventional links and wiki-style links, keeps navigation history, remembers reading positions, and can invoke an external editor. It also has expandable HTML details, CriticMarkup annotations, configurable width and alignment, gitignore-aware discovery, stdin input and a companion Neovim plugin called Preview. I would say the feature list is quite full for a terminal reader, and the wiki link support is the part that makes it more than a pager. It is free and open source, but it is a local TUI, not something I would deploy as a service, so it does not fit my homelab as it stands.

**For my projects:** Nothing for my projects, a terminal Markdown viewer for local docs; none of my projects has that job, and it is a local TUI with no Kubernetes path or service to replace.

## 16. 14 Best Free and Open Source Flat File Content Management Systems - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/10/web-content-management-systems.jpg)
**Source:** https://www.linuxlinks.com/best-free-open-source-flat-file-content-management-systems/ · **Karakeep:** `sb9d9le1beacqaurz5xrhhh0`

**In short:** LinuxLinks lists fourteen flat-file CMS options that store content in text files instead of a database. I would say they are fine for small sites and not worth it for me.

**Key points:**
- Fourteen systems named, all free and open source, all storing content in flat files rather than a database.
- Grav, Bludit, CMSimple, GetSimple CMS, WonderCMS, HTMLy, Automad, Typemill, Mecha CMS, HamsterCMS, Datenstrom Yellow, PluXml, BoidCMS and Reboot CMS.
- LinuxLinks frames flat files as easier to modify, edit, organise and migrate, with no database knowledge needed.
- Smaller website projects may get higher speeds than a relational database CMS, plus fewer security pitfalls and easier backups.

**Details:** This is a roundup of content management systems that keep everything in plain text files instead of a database. The list runs from Grav and Bludit to Reboot CMS, with JSON, XML and Markdown variants in between. I read about it, I did not run any of them, so this is me judging the idea rather than the code.

The pitch is sensible: no database to install, easier edits and migrations, and faster small sites with fewer security pitfalls and simpler backups. The downside is that a flat file CMS is a half-way house between a regular CMS and a static site, so you still own the server and the updates. For a small blog or intranet that is quite good job; for anything I already publish from git, it is too much.

I do not have a website project that needs a CMS right now, so this stays reading material.

**For my projects:** Nothing for my projects, a CMS for a website; nothing in my projects runs one and I already publish from git.

**Projects:**
- [Grav](https://getgrav.org/): Grav is a Modern, Crazy Fast, Ridiculously Easy and Amazingly Powerful Flat-File CMS, now with a first-party REST API and MCP server for headless and AI use.
- [Bludit](https://www.bludit.com/): Bludit is a web application to build your own website or blog in seconds. It.
- [CMSimple](https://www.cmsimple.org/): CMS ohne Datenbank - CMSimple - kostenloses Open Source CMS (Content Management System). Das Original. Für dieses Content Management System wird keine Datenbank benötigt.
- [GetSimple CMS](https://github.com/GetSimpleCMS-CE/GetSimpleCMS-CE): Welcome to the Community Edition of GetSimple CMS. Contribute to GetSimpleCMS-CE/GetSimpleCMS-CE development by creating an account on GitHub.
- [WonderCMS](https://www.wondercms.com/): WonderCMS is the smallest flat file CMS for building websites and blogs, runs only on 5 files.
- [HTMLy](https://www.htmly.com/): HTMLy is an open source databaseless PHP blogging platform. A flat-file CMS that allows you to create a fast, secure, and powerful website or blog in seconds.
- [Automad](https://github.com/marcantondahmen/automad): A flat-file content management system and template engine - marcantondahmen/automad.
- [Typemill](https://github.com/typemill/typemill): Typemill is a flat-file CMS based on Markdown and designed for informational websites like documentation, manuals, and handbooks. - typemill/typemill.
- [Mecha CMS](https://github.com/mecha-cms/mecha): Minimalist content management system. Contribute to mecha-cms/mecha development by creating an account on GitHub.
- [HamsterCMS](https://old.net.eu.org/): HamsterCMS - home.txt.
- [Datenstrom Yellow](https://github.com/datenstrom/yellow): Datenstrom Yellow is for people who make small websites. - datenstrom/yellow.
- [PluXml](https://github.com/pluxml/PluXml): A CMS to create lightweight websites with ease and without database. - pluxml/PluXml.
- [BoidCMS](https://github.com/BoidCMS/BoidCMS): Flat file CMS for building simple websites and blogs - BoidCMS/BoidCMS.
- [Reboot CMS](https://github.com/shaack/reboot-cms): A flat file, Markdown CMS in PHP with blocks structure. - shaack/reboot-cms.

## 17. GBP - graphical budget planner - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2022/08/financial-investment-stack-coins-finance-investor-with-trading-graph-growth-banking.jpg)
**Project:** [gbp](https://github.com/redmoon1945/gbp)
**Source:** https://www.linuxlinks.com/gbp-graphical-budget-planner/ · **Karakeep:** `cp3c9oj6n7oa76p7g3dgbszn`

**In short:** GBP is a local, desktop-only budget forecaster for future cash flows, and I would say it is neat but not something I would run.

**Key points:**
- Desktop application for personal budget forecasts, written in C++ by Claude Dumas
- Concentrates on future cash flows only; it does not record historical transactions
- Forecasts cash balances up to 100 years ahead
- Supports periodic and irregular income and expense streams, inflation and monthly growth patterns
- Stores data locally, has no internet access, and saves scenarios as JSON with CSV export
- Runs on Linux and Windows; licensed under GNU AGPL v3.0

**Details:** GBP is a desktop budget forecaster from Claude Dumas, licensed under GNU AGPL v3.0 and written in C++. It models future cash flows only: no transaction history, no bank import, just scenarios for income and expenses, with inflation, monthly growth patterns, heatmaps, pie charts, reports, JSON scenarios and CSV export. It runs on Linux and Windows and keeps data local. I would say it is a neat niche tool, but it is a desktop GUI with no server path, no API and no place in my homelab, so it does not land for me. The 100-year forecast is the headline number, and it is a bit much for a home budget, but the local-only data is the part I like. So yeah, that's that.

**For my projects:** Nothing for my projects, a desktop-only budget forecaster with no server path, API or place in my homelab.

## 18. 25 Best Free and Open Source Python Visualization Packages - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/11/futuristic-vr-headup-display-design-with-orbital-global-network-3d-rendering.jpg)
**Source:** https://www.linuxlinks.com/best-free-python-visualization-packages/ · **Karakeep:** `jnlx07k2iz1f8dq3bsh88orf`

**In short:** LinuxLinks rounds up 25 free Python visualisation packages; broad and useful as reference, but I would say none of it earns a slot in my projects today.

**Key points:**
- Lists 25 free and open source Python visualisation packages, all under open source licences.
- matplotlib is the most mature and main library; the best choice depends on the job.
- VisPy and Datashader are pointed at big data and real-time visualisation.
- Python was created by Guido van Rossum in 1991 and takes its name from Monty Python.

**Details:** LinuxLinks frames Python as a popular general-purpose language and then surveys 25 plotting and visualisation libraries, from matplotlib and seaborn to Plotly, Bokeh, Dash, HoloViews, Datashader, folium and Cartopy. The piece is a catalogue rather than a test: it says matplotlib is the most mature option, that the right library depends on the task, and that VisPy and Datashader suit big data where there are too many points to inspect one by one. All packages are open source. That is useful background if I ever need charts in Python, but it does not change anything I run today.

**For my projects:** Nothing for my projects, Python charting libraries, but none of my projects has a charting or visualisation component to replace or extend.

**Projects:**
- [matplotlib](https://matplotlib.org/): Matplotlib &#8212; Visualization with Python.
- [Diagrams](https://www.drawio.com/): Free diagramming application with 100M+ users. Store your data wherever you want—we can&#x27;t access it.
- [Bokeh](https://docs.bokeh.org/en/latest/): Official Bokeh documentation for interactive plots and dashboards, including the Python library and BokehJS. Explore guides, examples, and API references.
- [Dash](https://plotly.com/dash/): Dash is the open-source Python framework for interactive data apps and dashboards. No HTML, CSS, or JavaScript required. Get started free.
- [seaborn](https://seaborn.pydata.org/): Seaborn: statistical data visualization &#8212; seaborn 0.13.2 documentation.
- [Plotly](https://plotly.com/python/): Build interactive Python charts and graphs with Plotly.
- [VisPy](https://vispy.org/): VisPy | Scientific visualization from plots to applications &#8212; VisPy.
- [Vega-Altair](https://altair-viz.github.io/): Vega-Altair: Declarative Visualization in Python &#8212; Vega-Altair 6.3.0.post4+gb2ca919d documentation.
- [plotnine](https://github.com/has2k1/plotnine): A Grammar of Graphics for Python. Contribute to has2k1/plotnine development by creating an account on GitHub.
- [PyQtGraph](https://www.pyqtgraph.org/): PyQtGraph - Scientific Graphics and GUI Library for Python.
- [bqplot](https://github.com/bqplot/bqplot): Plotting library for IPython/Jupyter notebooks. Contribute to bqplot/bqplot development by creating an account on GitHub.
- [Vaex](https://vaex.io/): Out-of-Core DataFrames for Python, ML, visualize and explore big tabular data at a billion rows per second 🚀 | Pandas alternative.
- [PyVista](https://docs.pyvista.org/): PyVista is the foundational Python library for 3D visualization and mesh analysis in scientific computing and engineering. PyVista plays the same role for 3D data that pandas plays for tabular...
- [vedo](https://github.com/marcomusy/vedo): A python module for scientific analysis of 3D data based on VTK and Numpy - marcomusy/vedo.

## 19. inc.com, by link
![](https://www.inc.com/favicon.ico)
**Source:** https://www.inc.com/jason-aten/1password-got-hacked-and-somehow-managed-to-prove-its-point/91443546 · **Karakeep:** `x7lh8y17wfdvyjk9ue4hfcpd`

**In short:** The headline says 1Password got hacked and somehow managed to prove its point, but the article body was not available, so I cannot judge the claim or what it means for anyone running it.

**Key points:**
- The headline says 1Password got hacked and somehow managed to prove its point.
- No article body was fetched, so details, dates and scope are not in this digest.
- No candidate links were supplied for this item.
- It is a news article, not a tool or service I could run.

**Details:** The headline says 1Password got hacked and somehow managed to prove its point. I only have the title, because the body was not available, so I cannot say what was breached, what data was involved, or how the point was proved. I am not going to fill that in from memory. As a news piece it does not replace or extend any service I run, so there is nothing to act on here. I would say it is not much use as a digest item without the body. So yeah, that's that.

**For my projects:** Nothing for my projects, It is a news article about a password manager; none of my projects runs or replaces a password manager, so there is no service for it to land on.

## 20. Your Local AI Gets Smarter While It Dreams (Using songe), by Better Stack
![](https://i.ytimg.com/vi/_slIAc-CU60/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=_slIAc-CU60 · **Karakeep:** `iqxysodoctaugldxuevj0ti3`

**In short:** Songe is an open source proxy from Sue Labs that trains your local model on its own mistakes while you are away, and I would say it is an interesting idea but still early alpha.

**Key points:**
- Open source training engine from Sue Labs; runs as an OpenAI-compatible proxy between your agent and your local model server.
- Supports LM Studio, vLLM, Ollama, Llama CPP and MLXLM; saves every exchange in a local database.
- Quick dream takes a few minutes and adds preferences to the system prompt; deep dream takes an hour or more and trains a LoRA adapter with a teacher and student copy.
- Training needs Apple Silicon or an NVIDIA or AMD GPU; without one it only passes requests through and saves conversations.
- Only tested end to end on LM Studio on macOS and vLLM on Linux; will not train until it has collected enough conversations.
- Optional cloud mode redacts first and has a nightly spending limit; `songe undo` reverts a bad version.

**Details:** Songe runs as an OpenAI-compatible proxy between your coding agent and your local model server, logging every exchange while passing requests through. When you step away, it looks for corrections, retries and tool errors, turns them into lessons, and trains a LoRA adapter. A quick dream takes a few minutes and adds preferences to the system prompt; a deep dream takes an hour or more and has the model teach itself with a teacher and student copy. It checks a new adapter against held-out conversations and a judge before swapping it in, and `songe undo` reverts it. yeah, the catch is that it is early alpha: training needs Apple Silicon or an NVIDIA or AMD GPU, it only trains after enough conversations, and it has only been tested end to end on LM Studio on macOS and vLLM on Linux. For agent-fleet, that makes it a possible fit for the M1 Air's local model server, if that server is one of the supported ones and the model is not too small to benefit.

**For my projects:**
- agent-fleet: sit next to llm-hub on the M1 Air and train the local model on agent corrections and tool errors during off hours. Would fit if the M1 Air's local model server must be one of the supported backends and the model must be large enough to benefit from a LoRA.

**Spark (agent-fleet):** honcho could turn stored agent corrections into training data for Songe dream cycles on the M1 Air

## 21. PaddleNLP - natural language processing and language model toolkit - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2019/10/nlp-natural-language-processing-cognitive-computing-technology-concept.jpg)
**Project:** [PaddleNLP](https://github.com/PaddlePaddle/PaddleNLP)
**Source:** https://www.linuxlinks.com/paddlenlp-natural-language-processing-language-model-toolkit/ · **Karakeep:** `a816h677uqjl6yl88olq42ee`

**In short:** PaddleNLP is PaddlePaddle's open source NLP and language model toolkit, with distributed training, fine-tuning and inference. I would say it is more research toolkit than something I would drop into the homelab.

**Key points:**
- Open source under Apache License 2.0, written in Python, from the PaddlePaddle Authors.
- Covers NLP tasks such as text classification, named entity recognition and information extraction.
- Supports supervised and parameter-efficient fine-tuning, plus distributed training with data, tensor, pipeline and sharding parallelism.
- Includes inference optimisations, reduced-precision inference, quantization and deployment examples for language models.

**Details:** PaddleNLP sits on top of PaddlePaddle and gives researchers a toolkit for training, adapting and deploying language models. It covers the usual NLP jobs, from text classification and named entity recognition to information extraction, plus pre-training, supervised fine-tuning and parameter-efficient fine-tuning. The distributed training side is the big pitch: data, tensor, pipeline and sharding parallelism, with unified checkpoints and async checkpoint saving. Inference gets operator fusion, efficient attention, reduced precision and quantization, and there are examples for serving models.

It is free and open source, Apache 2.0, and written in Python. That is all good on paper. The catch for me is that it is a heavy training and model toolkit, not a service I can point at llm-hub or gpu-embedding and have it just work. I read about it, I did not run it, so this is desk judgement: useful if PaddlePaddle is already your stack, too much if you just want a model backend this month.

So yeah, that's that.

**For my projects:** Nothing for my projects, NLP training and fine-tuning toolkit; no project line does that job today, and it is not a drop-in for llm-hub or gpu-embedding.

## 22. RDoc - documentation generator for Ruby - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/01/013-coding.png)
**Project:** [rdoc](https://github.com/ruby/rdoc)
**Source:** https://www.linuxlinks.com/rdoc-documentation-generator-ruby/ · **Karakeep:** `vucvn351hbwk34ovmxyuw6w8`

**In short:** RDoc is Ruby's documentation generator, turning comments into HTML reference docs and a terminal ri browser. It is solid, but it has no Ruby project in my stack to point at, so it is not worth adding.

**Key points:**
- Generates HTML documentation from Ruby source files and C extensions.
- Parses RBS signature files and folds type information into the output.
- Ships two command-line utilities: rdoc for generation and ri for browsing.
- Supports RDoc markup, Markdown, RD and TomDoc.
- Free and open source under the Ruby Licence or GPL v2.
- By Dave Thomas and Ruby contributors.

**Details:** RDoc pulls classes, modules, methods, constants, attributes and comments out of Ruby source, then cross-links them and can run a local preview server with auto-refresh. It also emits coverage reports, configurable themes such as Aliki and Darkfish, and fits into Rake workflows. The RBS parsing is the interesting bit, since type signatures become part of the generated reference. I read about it, I did not run it. My homelab and code factory do not have a Ruby codebase, and docs-mcp is an index over manuals rather than a generator, so there is nothing for RDoc to replace or extend. I would say it is a good tool for Ruby shops and not for me.

**For my projects:** Nothing for my projects, It generates Ruby reference docs, but I have no Ruby codebase to document and docs-mcp only indexes manuals.
