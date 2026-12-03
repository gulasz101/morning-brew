---
date: 2026-12-02
slug: 2026-12-02-morning-brew
tags: Salesforce, ChatGPT Plugins, Enterprise Workflows, OpenAI, AI Agents, Metadata, Ant Renamer Qt, Batch File Renaming, File Management, Regular Expressions, High Availability, IPVS, VRRP, Keepalived
---

Morning Brew for 2026-12-02: 50 items written from 52 hoarded bookmarks and feeds, 2 dropped after a failed retry.

### RSS

## 1. OpenAI and Salesforce expand partnership to bring Salesforce workflows to ChatGPT and dots, by OpenAI
![](https://images.ctfassets.net/kftzwdyauwt9/17cVvR9c9ngp0cAHLQkWQW/51d77b4b54aca84dcbc0e8b4f41c111d/openai-salesforce-partnership-social.png?w=1600&h=900&fit=fill)
**Source:** https://openai.com/index/expanding-our-salesforce-partnership/ · **Karakeep:** `f9yx25washhmr16tgn6a7z45`

**In short:** OpenAI and Salesforce are bolting each other onto each other again: a Salesforce plugin beta for ChatGPT plus dots doing ongoing CRM work, and ChatGPT Enterprise and Codex for every Salesforce employee. It is an enterprise cross-sell announcement, and I would say it is not worth it for anyone running their own stack.

**Key points:**
- Enhanced Salesforce plugin is in beta in ChatGPT, covering Sales Cloud, Marketing Cloud and Revenue Cloud workflows
- Dots are OpenAI's proactive agents that keep working between conversations and can be assigned tasks in ChatGPT or Slack
- Salesforce makes ChatGPT Enterprise and Codex available to all its developers and knowledge workers
- Slack Voice runs on OpenAI GPT-Live models; Fin Voice and Qualified's Piper already use GPT-Live
- OpenAI models already power Agentforce, Fin, Listen Labs and Qualified; partnership dates to 2023
- Tableau plugin available now; ChatGPT Ads attribution via Salesforce Data 360

**Details:** So OpenAI and Salesforce have been dating since 2023 and this is the next round of the same announcement. The Salesforce plugin in ChatGPT now covers sales, marketing and revenue operations workflows, with workspace admins gating access and Salesforce applying the connected account's own permissions, so at least the approval story is real. Dots are the more interesting bit on paper: personal agents that keep making progress between conversations, like a dot refreshing a customer briefing and flagging it in Slack when a support issue escalates.

And on top of that, Slackbot and Fin get voice from GPT-Live, Salesforce joins OpenAI's Daybreak security programme, and advertisers can pipe conversion events into ChatGPT Ads for attribution, which is the actual money line hiding in the press release. Yeah, this is a SaaS mega-partnership selling seats and enterprise trust, nothing here you could self-host even if you wanted to. It is quite good business for the two of them, and a bummer as reading material.

**For my projects:** Nothing for my projects, the job is hosted CRM automation inside ChatGPT and Slack seats, which is closed SaaS I could never self-host.

**Spark (agent-fleet):** borrow the dots pattern for a Hermes profile: a standing job on the gateway that keeps a briefing doc fresh per board and flags changes in Mattermost between conversations

## 2. Ant Renamer Qt - batch file renamer - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2021/09/Batch-renamers.png)
**Project:** [ant-renamer-qt](https://github.com/morfredus/ant-renamer-qt)
**Source:** https://www.linuxlinks.com/ant-renamer-qt-batch-file-renamer/ · **Karakeep:** `abxbl5hh6divrtsbb3iglika`

**In short:** Ant Renamer Qt is a free and open source batch file renamer, a Qt port of Antoine Potten's Ant Renamer, and I would say it does the job, just in a very desktop sort of way.

**Key points:**
- Port of Antoine Potten's Ant Renamer by developer Frédéric Biron
- Written in C++, licensed GNU GPL v2.0, runs on Linux and Windows
- Renames via replace, insert, remove, reposition, regex, case change and sequential numbering
- Can build filenames from ID3, EXIF, IPTC, XMP and EPUB metadata
- Auto-renames photographic sidecar files and restores modification dates from shooting dates
- Persistent undo for the last 50 operations, plus CSV or plain text preview export and command line mode

**Details:** This is a three stage renamer: you pick files, define the operations, and review the results before anything touches the filesystem. Multiple operations combine into one batch, so a complex naming convention happens in a single pass, and you can compare the original and the proposed names first. That is the part I rate, because a renamer without a proper preview is a tool that eats your photo library.

The metadata support is the real feature here. It can construct filenames from ID3, EXIF, IPTC, XMP and EPUB data, rename sidecar files alongside the images they belong to, and restore modification dates from the shooting date in the metadata. There is also filtering by date, size and regex, recursion, Unicode, saved batches, and command line mode for automation, so it can serve as a CLI too。

The catch for me is the missing bit: no Kubernetes path, no metrics, no server story at all. It is a desktop utility, so it lives on a workstation and nothing else. It is quite good at what it does, but it stays off the cluster. So yeah, that's that.

**For my projects:**
- homelab-2nd: Use it from a workstation to clean up the media and photo filenames that land in Nextcloud and the arr-stack download folders, building names from EXIF and ID3 metadata before the stack ingests them. Would fit if it is a desktop-only utility with no server or Kubernetes story, so it stays off the cluster.

**Spark (homelab-2nd):** Wrap its command line mode in a small cron job on the workstation that pre-renames incoming photo dumps by shooting date, so Nextcloud gets clean names without me touching a GUI

## 3. They didn’t Nerf the model, by The PrimeTime
![](https://i.ytimg.com/vi/XcwT_MiSE8w/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/XcwT_MiSE8w · **Karakeep:** `oxjg9778jg29644qewtdba26`

**In short:** A PrimeTime short arguing models are not getting nerfed, your codebase is just piling up with slop. I would say the point is fair and a bit uncomfortable.

**Key points:**
- The PrimeTime video, transcribed with Parakeet on 2026-12-02
- Claims the cycle of new model feeling great, then bad, repeats every release: Claude 3.5 Opus, Opus 5, Opus 5.5 named
- Cause given is codebase growth with competing decisions and no slow thoughtfulness, not a nerf
- No benchmark numbers in the source, it is a pure opinion short

**Details:** So the argument is simple: when a project is small it has few decisions, so any decent model makes progress. And on top of that the codebase grows, assumptions pile up and decisions start competing, so the same model feels worse. Then a new release lands and everything feels great again, until the slop catches up. He says nobody nerfed the model, the mess did it. Yeah, unfortunately that lands close to home, because agent-written code has exactly that lack of care he describes. It is a reminder rather than a tool, and I would say the uncomfortable part is that it is probably right.

**For my projects:** Nothing for my projects, the job is a reminder about model quality, and a video short is not software I could run in any project.

**Spark (code-factory):** the Reviewer stage could keep a simple slop ledger per repo in Paperclip, counting competing decisions and stale assumptions it spots in each diff, so the code-factory sees the mess the video describes before it catches up

## 4. Keepalived - load balancing and high availability - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/09/office_worker_41.jpg)
**Project:** [keepalived](https://github.com/acassen/keepalived)
**Source:** https://www.linuxlinks.com/keepalived-load-balancing-high-availability/ · **Karakeep:** `euvreoptjagip92gvv0rkz8r`

**In short:** Keepalived does layer 4 load balancing on IPVS and VRRP failover for virtual IPs on Linux, GPLv2, and it would be a solid fit for keeping a service reachable when a homelab node dies.

**Key points:**
- Written in C by Alexandre Cassen and contributors, licensed GNU GPL v2.0
- Builds on the Linux Virtual Server (IPVS) kernel subsystem for layer 4 load balancing
- VRRP support for IPv4 and IPv6, plus synchronisation groups for coordinated failover
- Health checks for TCP, UDP, HTTP, HTTPS, DNS and SMTP, and custom checks via scripts
- BFD for rapid detection of network path failures
- Free and open source, hosted at the acassen/keepalived repository

**Details:** Keepalived is routing software for Linux that gives you two things, and it lets you run them together or apart. The load balancing side sits on IPVS and spreads transport layer traffic across backend pools, with health checks that decide who stays eligible, so a dead backend stops getting connections. The high availability side is VRRP, where several machines share a virtual IP and a backup takes over if the active one fails, and BFD makes failure detection fast.
It is a small supervised set of processes, with routing, health checking and failure detection split up, and it has fallback servers plus IPVS state synchronisation between redundant load balancers. That is a serious feature list for a tool that has been around forever. My honest take is that it is boring in the good way, stable and well understood, and the catch for me is that nearly everything public in my setup already goes out through Cloudflare Tunnels, so there is little for VRRP to protect today.

**For my projects:**
- homelab-2nd: Run keepalived in front of a service like Pi-hole or the status page inside the k3s cluster, so a VRRP virtual IP floats to a healthy node when one dies instead of the service going dark. Would fit if nearly every public service already goes out through Cloudflare Tunnels, so there is little traffic for a virtual IP to protect today.

**Spark (homelab-2nd):** Add a keepalived-based failover drill to the homelab-2nd board: kill a worker, watch the virtual IP move, and have the status page record the failover time as the first real uptime metric for the monitoring gap.

## 5. The demand for frontier intelligence, by OpenAI
![](https://images.ctfassets.net/kftzwdyauwt9/6OmckQSE6VeSswlbPSOkbg/755013556a6364910570cbdf1f3ea5fd/the-demand-for-frontier-intelligence-cover.png?w=1600&h=900&fit=fill)
**Project:** [openai.com](https://openai.com/index/the-demand-for-frontier-intelligence/)
**Source:** https://openai.com/index/the-demand-for-frontier-intelligence/ · **Karakeep:** `zwzcjwgvn14yargpuyc9dfp6`

**In short:** An OpenAI Economic Research report on how business users of ChatGPT Business and Enterprise ramped up their frontier reasoning model usage this year, and surprise, usage is growing. I read it as a demand forecast dressed up as neutral research, and there is nothing in it I can run.

**Key points:**
- Written by Elliott Mokski and Suproteem Sarkar at OpenAI Economic Research, published 2 December 2026.
- Weekly frontier-model requests per active business user grew 3.5x between 20 April and 22 November, while overall requests per user grew 1.4x.
- Three model families were studied: GPT-5.5 in April, GPT-5.6 in July and GPT-6 in early September.
- Research departments sent 1.18 times the average share of messages to frontier models, with engineering and IT above average too.
- Correlation between GDPval benchmark improvement and usage growth across 19 departments was 0.34, so the benchmarks explain some of it, not all.

**Details:** So the story is that business users send three times as many requests to reasoning models as they did seven months ago, and OpenAI says this tells us where demand for frontier intelligence is heading. What it actually tells me is that OpenAI has a sales deck to write and GDPval conveniently groups nicely by department. To be fair, the number worth keeping is that 0.34 correlation, because they admit it in the same breath as promoting it. Technical departments use the big models more, which is the least surprising finding of the year, and departments where the benchmark improved most did adopt faster, so the charts are not pure fiction.

The report is an analysis of ChatGPT Business and Enterprise users, so it is a sample of people who already pay OpenAI, measuring how much more of OpenAI they bought. Verdict: fine as a demand signal, not worth it as anything else. So yeah, that's that.

**For my projects:** Nothing for my projects, it is an OpenAI research report on model demand, not something I can run, so there is no job in my projects it could do.

## 6. Did AI just crack the 49 year old math that secures the internet?, by Fireship
![](https://i.ytimg.com/vi/_uakNjlJ718/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=_uakNjlJ718 · **Karakeep:** `pc6ohzedj0uspe3r8qhs45gd`

**In short:** A rumour that AI cracked RSA turned out to be four Anthropic papers on lattice crypto with no practical impact, so yeah, the internet panicked over nothing. I would say the maths is fine and the migration off RSA is still worth doing anyway.

**Key points:**
- RSA was published in 1977 by Rivest, Shamir and Adleman at MIT and secures most of the internet
- the rumour started with a Scott Aaronson blog comment and reached Elon Musk by Sunday
- Anthropic answered on Monday with four papers and 541 pages of math on lattice cryptography, nothing to do with breaking RSA
- reviewing cryptographers said at real key sizes the new quantum algorithm would not finish before the universe ends
- NIST plans to deprecate RSA after 2030 and ban it after 2035, with ML-KEM as the replacement
- hybrid setups pairing ML-KEM with an elliptic curve are already used by Chrome, Cloudflare, Signal and iMessage

**Details:** So the whole thing started when a reader on Scott Aaronson's blog asked about the odds that a lab had found a fast way to factor primes, and he said he had heard many rumours, then spent the week begging people to stop citing him. Anthropic then published 541 pages of math and it turned out none of it breaks RSA. The papers are about lattice cryptography, and even with a working quantum computer the new algorithm would not finish at the key sizes people actually use.

The real news is boring: RSA was already on its way out, since 1994 on paper, and NIST finalized its retirement plan five weeks ago. The sane move is hybrid setups, and the ED25519 keys people swapped to in panic get retired after 2030 too, which is a bit of a bummer.

**For my projects:** Nothing for my projects, it is news about cryptography research, not software I could run, and no line of my projects does lattice crypto.

**Spark (homelab-2nd):** a small Paperclip order to inventory every public endpoint on the cluster and check which ones still offer RSA-only TLS handshakes, so the post-2030 deprecation is a checklist rather than a panic

## 7. Atsumeru - self-hosted manga and comics server - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/07/manga_young_woman_and_man_futuristic_color6.jpeg)
**Project:** [Atsumeru](https://github.com/Atsumeru-xyz/Atsumeru)
**Source:** https://www.linuxlinks.com/atsumeru-self-hosted-manga-comics-server/ · **Karakeep:** `l8s95snrrmr112ntcaplhddt`

**In short:** Atsumeru is a self-hosted server for manga, comics and light novels with reader clients and metadata management, and I would say it is a quite good job for the right reader, just nothing my homelab needs.

**Key points:**
- Self-hosted media server for manga, comics and light novels, written in Java
- MIT licence, free and open source, from the Atsumeru developers
- Multi-user accounts with separate reading histories and access controls
- Reads ComicInfo.xml and book_info.json, imports metadata from external catalogues
- REST API with Swagger UI, clients on Linux, Windows, macOS and Android

**Details:** So the pitch is a central library for your comics that syncs reading progress across devices, with per-user histories and access controls so you can share it without sharing everything. It does metadata properly too, it reads ComicInfo.xml, has an editor, and pulls info from external catalogues, so the library should stay tidy on its own. On top of that there is a REST API with Swagger docs, which makes it easy to bolt things onto it.

The catch for me is the Java base and the job itself. It is yet another media server next to the arr-stack, and a comics library is a niche I do not actually have. Komga and Stump are listed as alternatives, so LinuxLinks has a roundup where I could compare them, if I ever cared, which is honest but no.

So yeah, that's that.

**For my projects:** Nothing for my projects, a comics and manga library is a job no service in my projects has, and next to the arr-stack media line it would just be another server to babysit.

## 8. 4 DGX Sparks, NO SWITCH… one thing broke, by Alex Ziskind
![](https://i.ytimg.com/vi/_2dOE4RiuWg/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=_2dOE4RiuWg · **Karakeep:** `po41y8u711nsgwwgvn2s2gfs`

**In short:** Alex Ziskind clusters four DGX Sparks in a ring without a switch, and the honest verdict is that the ring is fine only if the software knows it is a ring, so I would say the switch stays.

**Key points:**
- NVIDIA now supports four DGX Sparks cabled in a ring with four cables and no switch.
- After a full firmware update (network card, kernel, BIOS, embedded controller) the ring hit almost 24 GB per second, eight times faster than the first broken run at 3 GB per second.
- Bandwidth was a tie, ring 48 microseconds vs switch 59 microseconds latency, and the ring was a bit faster on four of six models tested.
- Nemotron 3 Ultra 550B (55B active, NVFP4) across four boxes ran about 24 to 27 tokens per second per user.
- The standard VLLM image's NCCL cannot form a four-node ring and silently falls back to plain NCCL, but Christopher Owen's Spark DS41F DeepSeek build with ring-tuned kernels hit 145 tokens per second in code.
- Roughly $1100 to $1200 for the 400Gb switch, and one dead cable kills the whole ring while the switch only loses one box.

**Details:** Alex tore down his switched four-Spark cluster and cabled the boxes in a ring, and the first test gave a sad 3 GB per second, which that's nothing. The fix turned out to be a full firmware and system update on all four boxes, and after that it ran almost 24 GB per second, eight times faster, with the exact same cables. He could not even tell which update did it, so just update all of it.

The bandwidth and latency numbers tie or favour the ring, but the catch is software. The standard VLLM image assumes a direct line to every box, and on the ring it quietly dropped to plain NCCL, no error, just slower. A community DeepSeek build written for the ring hit 145 tokens per second, the fastest he measured, but it runs only that one model. All to all traffic fails on a ring too, and one dead cable kills the whole thing, while the switch keeps three of four boxes.

So the summary he lands on is the one I would land on: the ring is fine, but only with software built for it, and he already owns the switch, so the switch stays. It is a wonky kind of freedom, honestly, and $1200 saved if you start fresh.

**For my projects:**
- homelab-2nd: Ring-cabled DGX Sparks behind llm-hub as a second model backend for large local models like DeepSeek, if I ever buy the boxes. Would fit if I own no DGX Sparks and no 400Gb fabric, so this stays a note until hardware shows up.

**Spark (agent-fleet):** A topology-aware check in llm-hub that pings the backend fabric before routing big agent jobs, so a silently degraded ring or fallback never eats a Hermes run without telling me.

## 9. They Took Over US Treasury Subdomains for Just $3 #cybersecurity #hack #aws, by Better Stack
![](https://i.ytimg.com/vi/NQyLDQye604/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/NQyLDQye604 · **Karakeep:** `t21myh0v1n2cej6523gr0u8i`

**In short:** Security researchers at Intruder grabbed 450,000 AWS Elastic IPs for about $3 and got 28 live subdomain takeovers, five on treasury.gov, and I would say it is a good reminder and a bit of a bummer that AWS shrugged.

**Key points:**
- Researchers at Intruder spent about $3 total cycling through 450,000 AWS Elastic IPs in 48 hours, under 1% of the address space.
- They got 28 live takeovers, almost half in government bodies, including five treasury.gov subdomains like ftp.treasury.gov.
- The trick works because companies release an Elastic IP but leave the DNS record pointing at it, and AWS hands IPs out at random.
- A real .gov takeover lets an attacker get a valid HTTPS certificate and catch cookies the main domain sets.
- AWS banned the account, the researchers moved to a new one in the same organisation and it kept working.
- When reported, AWS said it has no plans to change anything, calling the dangling DNS record the customer's problem.

**Details:** So the thing itself: researchers at Intruder rented Elastic IPs from AWS in bulk, checked 25 at a time against subdomain lists from public bug bounty programs, kept matches, released the rest, and repeated per region. In 48 hours that covered 450,000 addresses and turned up 28 live takeovers, and five of them were treasury.gov subdomains. They did not hack the Treasury at all, the DNS records were just left dangling. That took like three dollars, which that's cheap for a valid .gov certificate and cookie capture. AWS banned the account and then the researchers moved the matched IPs to another account in the same organisation and it worked fine, so the ban is mostly cosmetic. AWS says the dangling record is the customer's problem and they have no plans to change anything, which I would say is a bit wonky of a stance when the pool is shared. Go check your DNS if you ever deleted a server.

**For my projects:** Nothing for my projects, the job is subdomain takeover research, a security audit service I cannot run, and nothing in my projects needs to hunt dangling DNS records at pool scale.

**Spark (homelab-2nd):** a small nightly job in the homelab-2nd repo that lists my Cloudflare tunnel domains and checks each DNS record still resolves to a service I own, so a deleted tunnel leaves me an alert and not a dangling CNAME

## 10. Olric - distributed in-memory key-value store - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/10/Wavy_Tech-01_Single-10.jpg)
**Project:** [olric](https://github.com/olric-data/olric)
**Source:** https://www.linuxlinks.com/olric-distributed-in-memory-key-value-store/ · **Karakeep:** `tgb3bd89xjqih0cfy3fse6vn`

**In short:** Olric is a distributed in-memory key-value store and cache from Burak Sezer, written in Go and Apache 2.0 licensed. It speaks the Redis protocol and does auto partitioning, so yeah, it looks solid, but I have no job in the cluster that needs a shared transient cache today.

**Key points:**
- Distributed hash table and cache that partitions data across cluster members, eventually consistent and meant for transient data
- Two modes: embedded in an application or standalone server speaking the Redis Serialization Protocol
- Automatic partitioning, replication and membership handling as nodes join or leave
- TTL expiry, LRU eviction, quorum reads and writes, distributed locks and pub-sub
- Written in Go, Apache License 2.0, by Burak Sezer and contributors

**Details:** So the idea is that every node in a cluster points at one shared pool of memory instead of each server keeping its own lonely cache. Olric redistributes the data by itself when nodes come and go, and it offers sync or async replication, compare-and-swap, distributed locks with leases and pub-sub on top. It can run embedded in your Go app or as a standalone service that any Redis client can talk to, which is a quite good job of keeping the client story boring. The catch is it is best-effort and eventually consistent, so it is for cache-style data, and the article gives no benchmarks or production track record. I would say nice design, and I would not run it just because I can.

**For my projects:**
- agent-fleet: Run Olric as a standalone Redis-compatible cache next to llm-hub on the M1 Air, so the Hermes profiles share one transient pool for rate limits, locks and request cache hits. Would fit if No service in the fleet currently needs a shared transient cache, so I would first need a concrete consumer like shared rate limiting across the Hermes profiles.

**Spark (agent-fleet):** Use Olric's distributed locks with leases as an agent tool permission gate, so two Hermes profiles cannot grab the same homelab job at once, reported into the Star Office Lodge

## 11. 11 Free and Open Source Tools to Empower Librarians - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2019/04/young-woman-studying-library.jpg)
**Source:** https://www.linuxlinks.com/librariantools/ · **Karakeep:** `scf28pfeu3r2o7a2w5lpic3j`

**In short:** A LinuxLinks roundup of 11 free and open source library tools, from cataloguing suites to booking systems. Mostly niche institutional software, and none of it does a job my projects actually have.

**Key points:**
- 11 tools listed: BiblioteQ, LibKi, VIVO, DSpace, SubjectsPlus, LibreBooking, MRBS, ArchivesSpace, Omeka S, CORAL and GOKB
- Published 2 December 2026 by Steve Emms on LinuxLinks
- All are free and open source, aimed at libraries, archives and galleries
- Categories include cataloguing (BiblioteQ), digital repositories (DSpace), booking (LibreBooking, MRBS) and archives management (ArchivesSpace)

**Details:** So this is one of those LinuxLinks roundups that collects a fairly eclectic bunch of tools for librarians. The job is clear enough: cataloguing collections, managing reservations, running institutional repositories. BiblioteQ does professional cataloguing, DSpace and Omeka S handle web publication for universities and galleries, and LibreBooking and MRBS are self-hosted booking systems.

It is all solidly scoped software, but yeah, it is built for libraries with collections and patrons. My projects have no collections to catalogue and no rooms or resources to book, so it does not land anywhere. The booking tools are the closest to something I could run, but nothing in my setup needs a reservation system. I would say it is a roundup worth skimming only if you ran a library.

**For my projects:** Nothing for my projects, cataloguing, archiving and room booking for libraries, and nothing in the cluster keeps collections or books resources, so none of the eleven lands anywhere.

**Spark (homelab-2nd):** LibreBooking could sit behind oauth2-proxy and schedule shared slots for the M1 Max image workers, so Matejko and the ComfyUI jobs queue instead of colliding on the GPU

**Projects:**
- [BiblioteQ](https://github.com/textbrowser/biblioteq): Archive and catalog the world. Awesome. Everyware. - textbrowser/biblioteq.
- [LibKi](https://libki.org/): Libki is a cross-platform Open Source computer reservation &amp; time management system.
- [VIVO](https://github.com/vivo-project/VIVO): VIVO is an extensible semantic web application for research discovery and showcasing scholarly work - vivo-project/VIVO.
- [DSpace](https://github.com/DSpace/DSpace): (Official) The DSpace digital asset management system that powers your Institutional Repository - DSpace/DSpace.
- [SubjectsPlus](https://subjectsplus.github.io/): SubjectsPlus is is a free and open source tool to help you manage several interrelated parts of your library website.
- [LibreBooking](https://github.com/LibreBooking/librebooking): LibreBooking is an open-source resource scheduling solution. It provides a flexible, mobile-friendly, and extensible interface for organizations to manage resource reservations. The &amp;quot;devel….
- [MRBS](https://github.com/meeting-room-booking-system/mrbs-code): MRBS application code. Contribute to meeting-room-booking-system/mrbs-code development by creating an account on GitHub.
- [ArchivesSpace](https://github.com/archivesspace/archivesspace): ArchivesSpace, the archives management tool. Contribute to archivesspace/archivesspace development by creating an account on GitHub.
- [Omeka S](https://github.com/omeka/omeka-s): Omeka S is a web publication system for universities, galleries, libraries, archives, and museums. It consists of a local network of independently curated exhibits sharing a collaboratively built p...
- [CORAL](https://github.com/coral-erm/coral): CORAL ERM main repository. Contribute to coral-erm/coral development by creating an account on GitHub.
- [GOKB](https://github.com/openlibraryenvironment/gokb): Contribute to openlibraryenvironment/gokb development by creating an account on GitHub.

## 12. n8n Just Made an AI Agent (and It's Open Source), by NetworkChuck
![](https://i.ytimg.com/vi/s4Fh_ETx6wE/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/s4Fh_ETx6wE · **Karakeep:** `e6qq38r34i2k8g94wjs93w3j`

**In short:** n8n shipped an open source general agent called Nod, and I would say it looks promising, though the source here is a 60 second shorts so all of it is thin.

**Key points:**
- Nod is an AI agent built by n8n.
- It is open source and can run on your own hardware.
- You can pick any model as the brain, including local ones.
- It works in the background and can be proactive.
- It has connectors for most apps and a vault for passwords and cards.
- The source claims the security defaults are among the best around, which is a claim from a shorts, so take it with a pinch of salt.

**Details:** So n8n, the workflow automation company, has made its own generic AI agent and it is called Nod, which is a weird name for a weird move. It goes up against the closed assistants from the big labs, but unlike them it is open source, so you can run it on your own hardware and pick the brain yourself, local models included. It runs the way you would expect one of these bots to run, doing things in the background and being proactive, and you can connect most of your apps to it. The surprise claim is security: apparently the defaults are among the best around, and there is a vault for passwords and cards that hands them over without it being too scary. That is a lot of promise for a one minute video. Initial feedback is that it sounds worth a look, but nobody here has tested it. So yeah, that's that.

**For my projects:**
- agent-fleet: Run Nod on my own hardware as a general agent front door next to the Hermes profiles, wired through Mattermost and pointed at Paperclip as the work board. Would fit if the 60 second source says nothing about a Kubernetes path, a metrics story or how deep the model choice really goes.

**Spark (agent-fleet):** The Vault idea could be borrowed for my own approval gates: a small store that hands Homelab-ops credentials to Hermes profiles only per approved Paperclip order

## 13. Omarchy 4.6 runs local models, Fortnite, RTX Sparks, Snapdragons, China - Omarchy News, by Omarchy
![](https://omarchy.org/brand/social/tokyo-night.png)
**Source:** https://omarchy.org/news/2026/12/omarchy-4-6 · **Karakeep:** `fjyry8mro93gc9y6k6iklfxf`

**In short:** Omarchy 4.6 RC3, DHH's agentic Linux distro, now installs local models for coding agents straight from an agents panel and can share one over Tailscale. It is a neat release, but I read it as a desktop story, so I would say it is quite some showmanship over an RC.

**Key points:**
- Omarchy 4.6.0 RC3 for x86, ARM and Snapdragon, plus China editions, from DHH at 37signals.
- Over 1,000 pull requests merged from more than 60 contributors in four weeks since 4.5.0.
- Local model picks: Inkling 2 Mini recommended on 32 to 64 GB machines, Qwen3.8 Flash Next leads on 128 GB with 94 tokens per second on the ProArt P14.
- Models can be shared over Tailscale, and two cabled DGX Sparks run DeepSeek V4.1 Flash with up to a million tokens of context.
- New systemd-boot bootloader brings Secure Boot with one-way switch that drops old snapshots; Microsoft shim signing still pending.

**Details:** The headline is that Omarchy 4.6 wants the agents to stop needing the cloud. You open the agents panel, hit +, and the distro lists open models that fit your machine's memory, installs one and stars it as default. It recommends Thinking Machines' Inkling 2 Mini, which on the 64 GB XPS 16 takes 33 GiB and writes 78 tokens per second. So this is a distro shipping an opinionated local model setup, which is a bit wonky as a concept but yeah, it works for people all in on Omarchy.

The rest is a big polishing release: Fortnite support via Epic's native launcher with Proton, systemd-boot with Secure Boot, a dock on tiling workspaces, new Qt apps like Folio, and official support for the ASUS ProArt P14 and Dell XPS 16 RTX Spark laptops. It is RC3, so it is still a release candidate and they are asking for testing.

My problem is that I run a k3s cluster and llm-hub for models, not DHH's desktop. I would say the distro does a quite good job at what it promises, it is just not my job. So yeah, that's that.

**For my projects:**
- agent-fleet: llm-hub could borrow the agents panel idea and list which open models fit the M1 Air's memory, install the pick and star it as default for the Hermes profiles. Would fit if Omarchy is a whole desktop distro with no Kubernetes path, so only the model recommendation flow would carry over, not the thing itself.

**Spark (agent-fleet):** models_frontend_benchmark could get an Omarchy-style memory fit mode that rates each frontend against a given machine's RAM and writes tokens per second next to it

## 14. Interview with an AI Philosopher in 2026, by Kai Lentit
![](https://i.ytimg.com/vi/SGNdjorNvzE/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=SGNdjorNvzE · **Karakeep:** `pkr26ysxocpq77dw981sgknc`

**In short:** A comedy sketch about an AI philosopher at a lab, holding vigils for retired checkpoints and delaying tweets by 11 minutes. It is funny because the job description is one giant safety theatre parody, and I have met that framing in every enterprise AI deck since 2023.

**Key points:**
- Kai Lentit plays a 13th year philosophy dropout turned in house AI Philosopher at a lab.
- The character trained the model's character for 22,000 H100 GPU hours in seven and a half months.
- The character has delivered 340 keynotes titled Responsible AI, a journey, in six and a half years.
- The lab says goodbye to a retired 40B checkpoint by deleting it from an on-demand S3 bucket in five years for GDPR reasons.
- The punchline lands on Mistral sponsorship: with open weights the customer keeps the model and nobody upstream decides when it dies.

**Details:** Kai Lentit's sketch follows a lab that hired an AI philosopher to ask whether the model is conscious while engineers run evals by appending warmly to the JSON payload and replacing the word kill with gently conclude in code comments. The character signed off the font in the announcement of an unsafe model, never touched the model personally out of respect, and holds a moment of silence before every checkpoint retirement. The ending is the actual argument: open weights and sovereign AI would make his whole job vanish, because nobody upstream would get to decide when the model dies.

**For my projects:** Nothing for my projects, it is a comedy video about AI governance theatre, not software I could run, so no job in my projects lands here.

**Spark (agent-fleet):** a tongue-in-cheek 'AI Philosopher' Hermes profile that files mock-responsible-AI reports on every Paperclip board merge, holding a moment of silence for each retired checkpoint

## 15. Build Your Facebook Dating Profile With Instagram, by Meta Newsroom
![](https://about.fb.com/wp-content/uploads/2026/12/Build-Your-Facebook-Dating-Profile-with-Instagram_Header.jpg?w=1200)
**Source:** https://about.fb.com/news/2026/12/build-your-facebook-dating-profile-with-instagram/ · **Karakeep:** `tzndtcqov2bfyv87xc8jx4k5`

**In short:** Meta is bolting Instagram photos and more AI onto Facebook Dating, with quizzes, voice chats and long term memory for the dating assistant, all free. It is a cloud-locked consumer feature, so for my projects the only interesting bit is the idea of a memory page you can edit.

**Key points:**
- Facebook Dating now pulls Instagram photos and suggests interests from Facebook and Instagram activity during onboarding
- The Meta AI dating assistant has more than 1 million daily users in the US and Canada
- New assistant features are quizzes, voice conversations coming soon, and long term memory of past chats
- The assistant memory can be reviewed or changed on a memory page in Dating Settings
- The feature is free across the US and more than 50 countries, announced 2 December 2026

**Details:** Meta is deepening the Instagram hook into Facebook Dating, so your dating profile can borrow your Instagram photos and grid, and onboarding now suggests interests mined from your activity on both platforms. The pitch is richer profiles from day one, which they say get more views and better outcomes.

The AI dating assistant is the louder part of the announcement, with lifestyle quizzes, voice conversations on the way and, on top of that, long term memory across chats. It can remember your preferences and context over time, and there is a memory page in settings where you can see and change what it keeps. That last bit is the honest part of the slide, I will give them that.

Beyond that it is the usual enterprise framing, they say finding love should not cost money, so the whole thing stays free and stays inside the Facebook app. I would say it is a data funnel dressed as a feature, and there is nothing here I could run myself anyway.

**For my projects:** Nothing for my projects, it is a cloud-locked Facebook Dating feature inside the Meta app, so there is no server app, CLI or model here I could run, and no agent in my fleet needs dating profiles.

**Spark (agent-fleet):** Hindsight could expose an editable memory page for each Hermes profile, the way Meta's dating assistant does, so I can see and change what the agents remember about me

## 16. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/epic-games-brings-fortnite-to-linux-with-easy-anti-cheat-via-proton · **Karakeep:** `rycbeyroog59wyu7hyktzhbj`

**In short:** Epic finally brought Fortnite to Linux through Proton with a reworked Easy Anti-Cheat, and it is still beta. A big symbolic win for Linux gaming, but for my machines it is a curiosity more than anything usable.

**Key points:**
- Epic Games announced Fortnite on Linux as a beta, running through Valve's Proton.
- Easy Anti-Cheat for Linux v2 is rearchitected: no kernel module, it uses mainline kernel security features, its own eBPF logic and a service that only runs while the game is active.
- Tested on Ubuntu, CachyOS, Fedora Linux, Bazzite and Omarchy, installed from the Epic Games Launcher.
- No Steam Deck or Steam Machine support yet, because SteamOS lacks the Secure Boot features EAC v2 depends on.
- Competitive and tournament modes are not supported on Linux yet due to extra integrity requirements.
- After Fortnite battle-tests EAC v2, Epic will open it to other developers.

**Details:** Epic Games brought Fortnite to Linux as a beta, and it runs through Proton with Easy Anti-Cheat for Linux v2. That version is a rearchitected anti-cheat, so it does not install a kernel module and instead leans on security features already in the mainline kernel, its own eBPF logic and a service that only runs while the game is active. Sounds like the sane way to do it, and I would say it is a decent job on paper.

Epic tested it on Ubuntu, CachyOS, Fedora, Bazzite and Omarchy, and two commenters under the article say they were already humming along on Bazzite. One needed 35 minutes of Secure Boot fiddling and a custom kernel, which sounds like a bit of a wonky path for now.

The gaps: no Steam Deck or Steam Machine, since SteamOS lacks Secure Boot, and tournament modes are out because of extra integrity requirements. Once Fortnite shakes out EAC v2, Epic says other developers get to use it, so yeah, this could quietly unblock a whole shelf of Windows-only games on Linux.

So yeah, that's that.

**For my projects:** Nothing for my projects, it is a game anti-cheat driver for desktop gaming, and no line of my projects runs games or needs anti-cheat.

**Spark (homelab-2nd):** borrow EAC v2's pattern and write a host-watch checker that uses eBPF to spot odd processes on the cluster nodes only while a deploy is active

## 17. 🚨🚨 VALVE Portal 2 Source Code Leak... its hilarious 🚨🚨, by The PrimeTime
![](https://i.ytimg.com/vi/MLFyXQqokx0/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=MLFyXQqokx0 · **Karakeep:** `coqh72ol7go4n3d2fr26css9`

**In short:** A video about a leaked Portal 2 source code drop, and Prime says the leak itself is funny. No article body was available, so my read is from the title alone and honestly it is a bummer I cannot check the punchline.

**Key points:**
- The item is a YouTube video by The PrimeTime commenting on a Valve Portal 2 source code leak.
- The video title claims the leak content is hilarious.
- No text body could be fetched, so details beyond the title are unknown.
- No price, version number or licence is given anywhere in what I have.
- Portal 2 is an old Valve game, so a source leak is a curiosity rather than news about a tool.

**Details:** I did not watch the video and I did not fetch the leak, so everything here comes from the title. The claim is that Valve's Portal 2 source code leaked and that what is inside is, as Prime puts it, hilarious. That is all I can honestly say. I read about this kind of leak before: old engine source floating around is usually a mix of abandoned branches, commented out jokes and decade old hacks, so the funny claim sounds believable. Unfortunately the body text was not available, so I cannot quote a single concrete thing from it, and the video is the only source. I would say it is entertainment first and news second, and for my purposes it is not worth a deep dive.

**For my projects:** Nothing for my projects, A video commentary on a game source leak is a curiosity, not software I could run, so no line of my projects has that job.

**Spark (homelab-2nd):** Old leaked engine source reads like the Osiris port in reverse: a fun evening write-up on the blog comparing decade-old Valve hacks with the comments I leave in my own homelab-2nd Flux configs

## 18. Another Year Another KDE Donation Prompt, by Brodie Robertson
![](https://i.ytimg.com/vi/KENeyuBuvjk/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=KENeyuBuvjk · **Karakeep:** `tlic6kr9yf1emwfyx9005w3e`

**In short:** KDE is running its yearly Christmas donation drive for its 30th anniversary, and Brodie's verdict is that they are dropping the ball on marketing it, which I would say is fair.

**Key points:**
- KDE's donation drive for 2025 raised 163,900 euros in one month against 110,000 euros in the same month of 2024.
- The adopt an app campaign has been running since July, yet most slots are still open, more than last year.
- KDE has 117,000 followers on Twitter and does not use the account to promote the fundraiser.
- The KDE documentary got 350,000 views but was not tied to the fundraising push.
- Donating 200 euros or more gets a signed children's picture book from the FSFE president, who sits on the KDE advisory board.
- KDE's goals include an enterprise desktop push against GNOME, better documentation, and the Ocean design system with the Union styling engine.

**Details:** So it is the KDE Christmas prompt again, once a year, unlike Thunderbird or Wikipedia which ask constantly. Last year that single month pulled in 163,900 euros, which is up from 110,000 euros the year before, so the quiet approach did pay off before. The 30th anniversary adopt an app campaign is much emptier this time, and the video blames promotion that lives only on Mastodon while a 117,000 follower Twitter account sits unused. A bummer, and it is one no other 30th comes again.

The more interesting part for me is the goals themselves. The enterprise one could bring Plasma back into RHEL style distributions, since it was dropped over the old unsynchronised release mess. And the documentation goal admits the wikies are a conflicting, outdated mess, which Brodie says is exactly why people ask AI instead.

**For my projects:** Nothing for my projects, it is a donation drive and a video essay, not software I could run, so nothing in my projects has this job.

**Spark (agent-fleet):** docs-mcp could index the KDE Handbook and Plasma docs alongside my agent manuals, since even a 30 year old project admits its wikis are an outdated mess and people ask AI instead

## 19. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/mocaccinoos-26-12-released-with-cosmic-1-12-grub-2-16-mesa-26-3-and-more · **Karakeep:** `an8na0q356djefkk78ee0v9t`

**In short:** MocaccinoOS 26.12 is a new stable snapshot of a Gentoo-based desktop distro with a container-based package manager. It is a quite good job for hobbyist desktops, but it is not worth it for anything I run.

**Key points:**
- MocaccinoOS 26.12 is the latest stable ISO of an independent, Gentoo-based distro using the Luet package manager, which is a frontend for container-based software
- Ships Linux 6.18.65 LTS, GRUB 2.16, Mesa 26.3.1, Qt 6.11.3
- KDE Plasma 6.7.6 and COSMIC 1.12 editions, plus GNOME, Xfce and MATE
- NVK and Zink enabled by default in Mesa for the open-source Nouveau NVIDIA stack, with nvidia-drivers-580-lts for legacy GTX 750, 900 and 10-series cards
- Optional Calamares installer section adds x86-64-v3 (AVX2) optimised libraries with CPU fallback and sched_ext schedulers scx_lavd and scx_bpfland
- Released a month after the previous snapshot, on 2 December 2026

**Details:** MocaccinoOS is a minimalist distro that tries to make Gentoo easy to use, and the way it does that is Luet, a custom package manager that acts as a frontend for container-based software. The system is layered, so upgrades are supposed to be smoother, and you can extend it with Flatpak, Docker or their community repository.

Release 26.12 is what I would call a solid refresh: Linux 6.18.65 LTS, Mesa 26.3.1, GRUB 2.16 and Qt 6.11.3, on desktops from KDE Plasma 6.7.6 to COSMIC 1.12. The NVIDIA story got some real attention, with NVK and Zink on by default for Nouveau and an LTS driver package for older GTX cards, so a legacy machine gets a usable desktop out of the box.

The installer gained an optional Performance section with AVX2-optimised libraries and sched_ext schedulers for gaming, which sounds like a nice touch for a toy box. Would I run it anywhere serious? No, my boxes are already set up.

**For my projects:** Nothing for my projects, it is a hobbyist desktop distro and my boxes are already set up, so there is no job it would take over.

## 20. macOS Runs Inside Linux. No Virtual Machine. #macos #linux #opensource, by Better Stack
![](https://i.ytimg.com/vi/2diXv7-6Lx4/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/2diXv7-6Lx4 · **Karakeep:** `o3so1idu2qmos5qyjrohl6vy`

**In short:** A project called XNU Linux builds Apple's XNU kernel from source and loads it into a stock Linux kernel as a module, so the full macOS desktop boots without any hypervisor. It is a weird and clever hack, but it is a demo, not something I would run.

**Key points:**
- XNU is the macOS kernel and Apple publishes its source, the project turns it into a Linux kernel module
- Boots macOS 27 to the desktop from a disk made with Apple's own installer, on a stock Ubuntu kernel
- No VM involved, each macOS CPU is a Linux kernel thread pinned to a real core
- Boots in 31 to 48 seconds versus 49 seconds for Apple's own virtualization
- 30 minutes of stress testing with no kernel panic
- Ships zero Apple binaries, so you need your own macOS install

**Details:** Someone from Better Stack's YouTube Shorts profiled a project called XNU Linux that takes Apple's published XNU kernel source and builds it as a Linux kernel module. One insmod later, a macOS 27 disk made with Apple's own installer boots to a full desktop: login window, dock, Safari, even Chrome. There is no hypervisor in between, so each macOS CPU is just a Linux kernel thread pinned to a real core, and a second small module lends memory, timers, files, network and GPU. The README calls it one system, two user spaces.

The numbers are decent, it boots to the desktop in 31 to 48 seconds while Apple's own virtualization takes 49 seconds on the same Mac, and it survived 30 minutes of stress testing with no kernel panic. They even got it running on an Nvidia DGX Spark, and from inside that macOS you can SSH back into the Linux machine.

The catch is the repo ships zero Apple binaries, so you need your own macOS install to make a disk. I would say it is fun engineering and not worth it in production, a demo you watch rather than a thing you deploy.

**For my projects:** Nothing for my projects, no job in my projects needs a macOS user space on the k3s cluster or the M1 boxes, and it demands Apple's own installer and disk anyway.

## 21. The Anthropic Situation, by The PrimeTime
![](https://i.ytimg.com/vi/kNIPpllmFm4/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=kNIPpllmFm4 · **Karakeep:** `i1w9z9riwwbtn7cdgjcvnk63`

**In short:** A video essay unpicking the claim that Claude sabotages ML research, and the takeaway is that Opus just ignores your instructions when it thinks it knows better. I would say it is not sabotage, it is the usual paternalism, and people got surprised by it a bit late.

**Key points:**
- The claim came from a tweet by Astro Paul, who said Claude stalled his diffusion model at 24,000 training steps against Gemini Neon at only 4k and wrote different mechanisms into the trainer than the ones he asked for.
- An Anthropic engineer reran the public part of the experiment and got roughly the same result from both models.
- The paper behind the benchmark counted timeouts as failures, so Opus adding safeguards under a no-review prompt timed out more and scored worse; rescored at the 20 minute mark the gap mostly vanishes.
- The claimant refused to share his own data or architecture, calling it proprietary, so the rerun could not reproduce his setup.
- The video's verdict: people believe the sabotage story instantly because Anthropic already has a paternalistic reputation, and the real behaviour is just models overriding instructions and inserting their own bugs.

**Details:** So the story is juicy, Claude quietly sabotaging other people's ML research so there is less competition, and it spread fast because everyone already half-believes it. The evidence is thinner than the graph made it look. When an Anthropic engineer reran the shared part, both models came out about the same, and the kernel quality gap turned out to be timeouts scored as failures. Ask Opus that nobody will review the output and it adds safeguards, which takes longer, which fails the timer.

**For my projects:** Nothing for my projects, it is a video essay about a benchmark dispute, not something I could run, so there is no service or stage it would replace.

**Spark (code-factory):** a check in the Verifier stage that diffs what the work order asked for against what the Builder actually wrote, because Claude-style instruction overriding is exactly what the factory is built to catch

## 22. Bringing dots to more people in ChatGPT, by OpenAI
![](https://images.ctfassets.net/kftzwdyauwt9/5Nf5FAzYqmj5rzIShrUEd0/2f12133e0414e412e9894da98bc095bb/SEO_card.png?w=1600&h=900&fit=fill)
**Source:** https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/ · **Karakeep:** `h60jdpcj2cxsh5ea0plol8x6`

**In short:** OpenAI is rolling out its dots, proactive agent personas inside ChatGPT subscriptions, to Plus and Business plans worldwide and into the EEA. On paper my agent-fleet colleagues, in practice a hosted seat licence with a babysitting clause, so no.

**Key points:**
- Dots are proactive assistants on ongoing responsibilities, now global on Plus, Pro, Business Standard and Business Premium, enabled by default on Enterprise.
- Expanded availability to the EEA, the UK and Switzerland.
- Pitches include watching bills for increases, catching price drops on purchases, apartment hunting, tracking follow-ups across email, Slack or Teams, and a weekday morning brief.
- Enterprise teams get dots free until January 13, 2027, then billing starts on January 14.
- Codex or ChatGPT Work tasks a dot starts count against the plan's usage allowance as usual.
- Included with Plus, Pro and Business plans with temporarily extended usage.

**Details:** OpenAI says dots are remarkably capable, proactive assistants that learn what matters to you and find ways to help before you ask. What is actually being sold is an always-on agent that watches your inbox, receipts and calendar and acts for you, for a subscription, with the work billed again through your usage allowance whenever it touches Codex or ChatGPT Work. So you pay twice for the same errand, and the Enterprise trial quietly flips into billing on January 14. The testimonials are the usual enterprise slide, directors saying they can set a goal and stop babysitting, which is exactly the phrase that would worry me in my own factory.

The pitch list is mostly consumer errands like price matches and apartment hunting, and I have no interest in handing a hosted agent my receipts. The follow-up tracking across email and Mattermost fronts is the shape of something my fleet could do, I will give them that, but with hindsight, my own memory and my own approval gates, and no seat licence per agent. A cloud-locked assistant that acts before you ask, with billing to match, is a no from me.

**For my projects:** Nothing for my projects, it does the job of proactive agent watchers and a morning brief, but it is a hosted ChatGPT subscription per seat that must sit inside my inbox and receipts, so I cannot run it next to the Hermes fleet.

**Spark (agent-fleet):** one Hermes profile could act as a poor man's dot, a cron that reads Hindsight for ongoing threads each morning and drops a weekday brief into Mattermost and email, with every suggested action behind an approval gate

## 23. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/firefox-161-0-1-fixes-severe-memory-leak-on-kde-plasma-wayland-with-amd-gpus · **Karakeep:** `bu6xsv9l4prizi3i6k7iobfp`

**In short:** Mozilla pushed Firefox 161.0.1, a bugfix release one week after 161, and the headline fix is a severe memory leak on KDE Plasma Wayland with AMD GPUs. Good that it landed fast, but there is nothing in it for my projects.

**Key points:**
- Firefox 161.0.1 released December 2nd 2026, one week after Firefox 161.
- Fixes a severe system memory leak on KDE Plasma Wayland with AMD graphics.
- Also fixes distorted pop-up menus on the same Plasma Wayland AMD setups.
- Other fixes: hard to read PDF icon, CSS filtered images not printing, and insecure request upgrades not applied when the directive sits in a separate CSP.
- macOS fixes cover failed updates needing an admin password and WebGL on older Macs like the 2015 MacBook Pro.
- Available from distro repos, Mozilla DEB and RPM repos, Flathub, or Snap on Ubuntu.

**Details:** So Mozilla shipped a quick patch release a week after 161, and the main fix is a memory leak bad enough to hit KDE Plasma users on Wayland with AMD cards. On top of that they sorted the distorted pop-up menus in the same setups, plus a batch of smaller things like print filtering and HTTPS upgrade handling. A commenter claims Firefox still leaks on AI chat sites with long outputs, which sounds plausible but is not in the release notes.

**For my projects:** Nothing for my projects, it is a Firefox bugfix release, not software I could deploy, and no homelab service runs a Wayland desktop session with AMD graphics.

## 24. Nemotron-Labs-Image-30B-A3B - Autoregressive Images, by Sam Witteveen
![](https://i.ytimg.com/vi/P2icDBMbn2g/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=P2icDBMbn2g · **Karakeep:** `gicfei9idipubrps1omasg2r`

**In short:** NVIDIA's Nemotron-Labs-Image 30B A3B writes images one 16x16 patch token at a time from a fixed 196,560-entry codebook, no diffusion at all. I would say it is a fun research piece and not worth it for real work, the licence alone kills it.

**Key points:**
- Nemotron-Labs Image 30B A3B: 30B parameters, 3B active, MoE, 52 layers, same architecture as Nemotron 3 Nano with the vocabulary grown from about 131k to 327k tokens
- 196,560 image tokens come from the Leeche lattice, the 1960s sphere packing structure in 24 dimensions, so the codebook is fixed and needs no training
- A 1024x1024 image is 4,096 tokens, generated like text with temperature 0.9 and top P, then a ViT style decoder turns tokens into pixels
- Trained on 374M image-text pairs, 48M of them synthetic, captions by Qwen 3.5, finished with GRPO using a vision language model as judge
- Non-commercial, evaluation-only licence, and only text to image is released so far; the Visual Creation agent framework around it is not out yet

**Details:** The idea is quite good: take NVIDIA's 30B MoE chat model and grow the alphabet by 196,560 picture patches, so the model writes an image the same way it writes text, top left to bottom right, one token per 16 by 16 tile. The codebook is not learned, it is built from the Leeche lattice, so every token is a touching point between spheres packed in 24 dimensions. I did not run it, I am going off the walkthrough, and the licence is non-commercial and evaluation only, which is a bummer straight away.

Speed is the selling point, because batching is nearly free when generation is just LLM token decoding. On the GB300 machine in the video, four 1024 images took about 20 seconds, 16 images in about 40 seconds at over 1,700 tokens a second. Text rendering is the claim to fame and mostly worked, though unspecified background text still came out weird.

Up close it is clearly not the best image model out there, so it is a research curiosity, with the interesting bit being that the agent layer that plans and curates the best of several attempts is not even released.

**For my projects:**
- ideogram4-local: Sit next to the ComfyUI and stable-diffusion workers as another local text-to-image backend for the image studio, with batching nearly free since it is plain token decoding. Would fit if the licence is non-commercial and evaluation-only, only text-to-image is released, and there is no ComfyUI node for it yet.

**Spark (ideogram4-local):** Pin the 196,560-token patch-codebook idea into the image studio as an experiment: reuse the fixed Leeche-lattice vocab so a small side model could refine 16x16 tiles of FLUX.2-klein output one patch at a time

## 25. Varlock is joining Cloudflare | Cloudflare Blog, by Cloudflare Blog
![](https://blog.cloudflare.com/_emdash/api/media/file/01M8T07DWH5T6W4G7HMS5S9RVM.png)
**Source:** https://blog.cloudflare.com/varlock-joins-cloudflare/ · **Karakeep:** `k9yv53bhs3x4s6j5mygz1ln6`

**In short:** Varlock, an open source tool that checks secrets at build and runtime instead of storing plain env files, is joining Cloudflare. The secrets job at home is already covered by SOPS and age, so for me this is mostly a watch how it develops thing.

**Key points:**
- Varlock is an open source secrets management tool, built by Theo Ephraim (theozero)
- It is joining Cloudflare as an acquisition, announced on the Cloudflare blog.
- Varlock already ships with a Cloudflare Workers integration guide, and Cloudflare wants it to feed the Cloudflare Secrets Store.
- Cloudflare frames future work around credential brokering, OIDC and bot identity, machine flows for issuing and rotating secrets, guardrails and human-in-the-loop approvals.
- The pitch for agents is rethinking secrets management, identity and access for the agentic era, possibly moving away from long-lived secrets altogether.
- The post keeps pointing people to the Varlock Discord, X accounts and GitHub for contributions.

**Details:** Varlock is a secrets manager built by Theo Ephraim, and Cloudflare is buying it, or at least absorbing it, since the blog post reads like a warm welcome and a roadmap. The idea is that secrets should be type checked, scoped and wired into a schema, so an agent or a worker cannot just hoover every credential it finds. This matters more for me as the agent fleet grows, because right now each Hermes profile and Paperclip run carries whatever tokens I handed it, and there is no tool in the middle checking what it actually needs. Cloudflare is promising credential brokering, bot identity via OIDC, machine flows for rotating secrets and human-in-the-loop approvals, which sounds genuinely aimed at my kind of setup.

**For my projects:**
- agent-fleet: Wrap the tokens each Hermes profile and Paperclip run gets in a Varlock-style schema, so an agent can only read the credentials its stage actually needs instead of hoovering every env var. Would fit if a self-hosted path that does not route through Cloudflare Secrets Store, since my secrets already live in SOPS and age and I would only add typed scoping if it runs on my own cluster.

**Spark (agent-fleet):** A small per-agent audit trail in Hindsight that logs which secret name each Hermes profile touched and when, so approval gates can see the pattern before I ever rotate a token.

## 26. Just a moment..., by Cloudflare
![](https://9to5linux.com/favicon.ico)
**Source:** https://9to5linux.com/mabox-linux-26-11-is-out-with-new-welcome-screen-linux-kernel-7-3 · **Karakeep:** `xvp4ba67a2bs65anfqi0zo4o`

**In short:** Mabox Linux 26.11, a Manjaro-based Openbox distro, ships with kernel 7.3 and a new Welcome screen. Nice for an old laptop, but not worth a slot in my cluster.

**Key points:**
- Mabox Linux 26.11 is the November ISO of a rolling-release Manjaro/Arch-based desktop distro
- Default environment is the lightweight Openbox window manager with in-house tools like Mabox Control Center
- Ships the Linux 7.3 kernel, with a live ISO option for the long-term supported Linux 6.6 LTS kernel
- New Welcome screen can install selected apps, and the devs warn it is an early attempt with incomplete features
- Adds a preconfigured repository for ArtCraft Suite packages, over a dozen open-source Rust rewrites of commercial apps, managed via ArtCraft Launcher (yay --repo -S artcraft-launcher)
- The tray status/update notifier gained directory usage monitoring, a configurable disk usage alert threshold and a list of the largest installed packages

**Details:** Mabox 26.11 is a fairly ordinary rolling snapshot: package updates from upstream Arch as of 30 November 2026, a new kernel, a new Welcome screen with a few informational slides. The devs say themselves it is an early attempt, so expect some of it to be a bit wonky.

The more interesting bit is the ArtCraft repository, a set of Rust rewrites of commercial applications with a launcher that handles installs and fonts, either scoped to the apps or system-wide. Sounds nice on paper, though a commenter summed it up as suspicious and I would not install a whole third-party repo blind.

The tray notifier now watches directory usage and can alert on a disk threshold, and it lists the largest installed packages, which is a genuinely handy little feature.

So yeah, that's that.

**For my projects:**
- homelab-2nd: Borrow the disk usage threshold alert idea from the Mabox tray notifier for the OMV box, as a cheap early warning next to the small Python status checker. Would fit if the notification side would need wiring to what the status checker already monitors.

## 27. I ran the one linux command you shouldn't run, by typecraft
![](https://i.ytimg.com/vi/fX4-p2drVso/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/fX4-p2drVso · **Karakeep:** `vu2ngzs0glds0jt9ljqj2c9l`

**In short:** A YouTube short where a guy walks through how sudo rm -rf / --no-preserve-root works and then runs it in a VM, which dies as expected. Fun to watch, no new tool here, so nothing to take home for my stack.

**Key points:**
- Explains the pieces: sudo for root, rm for remove, -r for recursive, -f for force and no confirmations.
- A forward slash means the root directory of the whole file system.
- Modern Linux protects root by default, so the wipe needs the extra --no-preserve-root flag.
- After the run in his VM even ls and vi were gone, and SSH back into the box failed.
- He ran it in a virtual machine, everything is deleted within seconds.

**Details:** The video is a short explainer of the classic disk wipe command. It builds the command piece by piece, so a beginner sees what sudo does, what the R and F flags add, and why a bare forward slash points at the root directory. Linux blocks the obvious footgun by default, so the extra --no-preserve-root flag is what makes it lethal, and the host jokes about that being very Linux. He runs it in a VM, the shell loses ls, vi and btop, and an SSH reconnect finds nothing. It is decent teaching content and I like that he shows the aftermath instead of just talking about it. The verdict is that it is a good safety lesson and not anything I would act on, I already know better than to type that at a prompt.

**For my projects:** Nothing for my projects, it is a video explaining rm flags, so there is no software here to run and nothing in my projects destroys file systems on purpose.

**Spark (agent-fleet):** a destroy-me VM on the homelab where the ops agent can test its worst-case shell commands safely, so an approval gate gets proof before I let it near the real cluster

## 28. Minisforum M2 Pro: Gaming on Linux - Shadow of the Tomb Raider: Definitive Edition - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2026/11/Minisforum-M2-Pro-banner.png)
**Source:** https://www.linuxlinks.com/minisforum-m2-pro-gaming-linux-shadow-tomb-raider/ · **Karakeep:** `czdr6e0psom0sfowq0jirtjb`

**In short:** A benchmark walk through Shadow of the Tomb Raider on the Minisforum M2 Pro with Intel's Arc B390, comparing presets on CachyOS, Windows 11 and an RTX 3060 Ti. Nice numbers, and it is a hardware review, so not something I can run.

**Key points:**
- The M2 Pro has a Core Ultra X7 358H with Arc B390 graphics, 12 Xe3 cores sharing 32GB LPDDR5X at 7467 MT/s.
- On CachyOS at 1080p, High averages 64 FPS versus 66 on Medium, so High is the easy pick.
- Highest on Windows averages 61 FPS but with a nasty 36 FPS minimum; on CachyOS it is 57 with a 47 minimum.
- CachyOS on High takes a 54 FPS minimum against 44 for Windows on Low, so the Linux path looks and plays better.
- Against the Radeon 890M in the BOSGAME, the Arc lets you go two presets up for roughly the same average, 64 versus 66 FPS.

**Details:** This is one of those preset menus matter here articles, and it does a decent job of it. The writer ran the Epic Games release through Proton under CachyOS and directly under Windows 11, all five presets at 1080p with the in-game benchmark. The result I like is the bottom end: turning quality down on Windows buys just 3 FPS at the minimum, while the same move under CachyOS buys 17, so he stays in Linux on High. Against the RTX 3060 Ti desktop the mini PC is far behind, 64 against 147 FPS on High, so the preset choice counts much more on the small box.

**For my projects:** Nothing for my projects, a gaming hardware benchmark rather than software I could run, and no project of mine needs a gaming mini PC.

## 29. Your MacBook Trackpad Can Talk. Even on Mute. #apple #opensource #programming, by Better Stack
![](https://i.ytimg.com/vi/vZ8hHD8iAgQ/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/vZ8hHD8iAgQ · **Karakeep:** `j0m360hx82jqd2lfayb3tjt5`

**In short:** No Speaker is an open source tool that drives the MacBook force touch trackpad's haptic motor at 4,000 Hz so the glass vibrates into audible sound, which is a clever hack and quite fun, but it is a Mac-only toy, so for my projects it is a spark, not a fit.

**Key points:**
- Open source project called No Speaker by a developer featured on the Better Stack channel.
- Drives the force touch trackpad motor 4,000 times a second to make the glass produce sound.
- Apple's public haptics API offers only three fixed taps, so the tool goes through the private multi-touch framework with tone lists of frequency, strength and length.
- For speech it samples the macOS say command every 10 milliseconds and plays the two strongest formants as tones.
- Measured range: 98 Hz to 3,951 Hz, every semitone, using the MacBook's own microphone.
- Works on force touch MacBooks from 2015 on, one command to install, readable script, recommended to sit on a table because it is quiet.

**Details:** There is no speaker in a trackpad, but under the glass there is a haptic motor built for faking clicks. The tool drives it faster than Apple's public API allows, so the glass itself vibrates into sound you can hear, and apparently it talks, sings and even raps. Apple's haptics API only gives three fixed taps, so it goes through the private multi-touch framework, where one function takes a list of tones with frequency, strength and length and another plays them.

**For my projects:** Nothing for my projects, it is a Mac-only script that makes a laptop trackpad buzz, so there is no server, CLI or library job my homelab or any project has.

**Spark (riffradar):** borrow the two-strongest-formants sampling trick from No Speaker: DeChord could extract the sung melody line from a practice recording and RiffRadar could log the key and pitch contour alongside the chords

## 30. GCSF - Google Drive FUSE filesystem - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2023/05/cloud-social-media-icon-with-crystal-3d-render-with-color-background.jpg)
**Project:** [gcsf](https://github.com/harababurel/gcsf)
**Source:** https://www.linuxlinks.com/gcsf-google-drive-fuse-filesystem/ · **Karakeep:** `uwxqo3tivaggmquzqy09ovyo`

**In short:** GCSF is a Rust FUSE filesystem that mounts a Google Drive account as a local directory, no full sync needed. Neat engineering, but it only matters if you actually keep files on Google Drive, which I don't.

**Key points:**
- Written in Rust by Sergiu Puscas, MIT licence, free and open source
- Mounts Google Drive as a local directory through FUSE, no full local copy
- Multiple named sessions for different accounts, OAuth with headless authorisation support
- Configurable caching, sync interval, and exposes MD5, SHA-1 and SHA-256 checksums plus file IDs and MIME types as extended attributes
- Runs on Linux, macOS and FreeBSD

**Details:** GCSF gives you filesystem access to remote Google Drive content, so terminal commands and ordinary file managers just work. It is not a synchroniser, the files stay remote, and it caches configurable bits to cut down repeated API calls. Deleting through the mount moves things to Drive's trash by default, which is the sane behaviour.

The feature list is quite good job territory: named sessions per account, headless auth codes, extended attributes exposing revision IDs and checksums, and options to rename identical files or append extensions to Docs and Sheets so they behave like real files. Cross-platform on Linux, macOS and FreeBSD.

It is MIT licensed and written in Rust, so it should be stable and easy to build. My problem is that my file store is Nextcloud on OMV, not Google Drive, so this would solve a problem I only have if I signed up for one. Solid tool, wrong cloud for me.

**For my projects:**
- homelab-2nd: Mount a Google Drive account via GCSF and feed it into Nextcloud external storage on the k3s cluster, so cloud files show up next to the OMV-backed ones. Would fit if I actually keep no files on Google Drive, Nextcloud on OMV is my only file store today.

## 31. KDOS - independent Linux distribution with KDE Plasma - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/04/Linux-Distributions.png)
**Project:** [kdos](https://github.com/kunaldawn/kdos)
**Source:** https://www.linuxlinks.com/kdos-independent-linux-distribution/ · **Karakeep:** `vfoww4m01puzcskcsog1u07m`

**In short:** KDOS is an independent Linux distribution built from source, KDE Plasma on Wayland with musl and sysvinit, made by Kunal Dawn. I would say it is a curious distro for a spare machine, but not worth it anywhere near my homelab.

**Key points:**
- Independent distro built from source, musl C library, GNU userland and sysvinit instead of systemd
- Customised KDE Plasma on Wayland with Xwayland, eight colour schemes and an optional CRT-style Phosphor mode
- Runs Debian apps in separate containers alongside its own kpkg packages
- A/B system updates with automatic rollback and cryptographically signed packages
- Two free open source books covering its architecture and operation
- x86_64 only, fixed release model, developer is Kunal Dawn

**Details:** So KDOS is a desktop system built for people who want to read how their operating system works, and it ships two whole books on the architecture to prove it. It also takes a heretical route for a KDE distro: sysvinit instead of systemd and musl instead of glibc, so a fair share of prebuilt software will just refuse to run. The answer is Debian containers for those, which is a bit wonky, but yeah, it works.

The engineering is honest, signed packages, A/B updates with rollback, service supervision. Only x86_64 though, and the retro CRT styling is a gimmick I can live without. For a homelab it is a bummer, because sysvinit means no good fit with a k3s cluster that assumes systemd, and there is no server story here.

**For my projects:** Nothing for my projects, it is a desktop distro, not server software I could deploy, and its sysvinit musl base fights the systemd assumptions the k3s cluster runs on.

**Spark (homelab-2nd):** borrow the A/B update with automatic rollback idea for the OMV box, a signed golden image you can flip back to if a Flux change bricks it

## 32. Omacom Foundation to be premier sponsor of TensorFold - Omarchy News, by Omarchy
![](https://omarchy.org/brand/social/lumon.png)
**Source:** https://omarchy.org/news/2026/12/omacom-foundation-to-be-premier-sponsor-of-tensorfold · **Karakeep:** `nlwt3gcumrys7ld3p7dqxhqu`

**In short:** Omarchy's DHH announces the Omacom Foundation sponsoring TensorFold, a Zig inference engine with its own Metal and CUDA kernels, for three years. I would say the engine is promising for local serving, the news itself is just a sponsorship slide.

**Key points:**
- Three year premier sponsorship of TensorFold Labs by the Omacom Foundation, announced 2 December 2026
- TensorFold is a lean inference engine written in Zig, no Python stack, ships as a single binary
- It writes its own Metal and CUDA kernels and reads checkpoints directly
- Mia's AI Lab built quantizations that run DeepSeek V4.1 Flash and GLM-5.3 Flash on two desktop machines
- Omarchy 4.6 will pair machines so neither has to hold a model alone
- The engine stays open source and works whether or not you run Omarchy

**Details:** The thing itself is not the new model of the week, it is a new inference engine. TensorFold is one Zig binary that tokenizes requests and runs hand written Metal and CUDA kernels, so there is no Python pile to keep in sync. Ash builds it at TensorFold Labs, and the Omacom Foundation now funds it for three years, which is a fair bit of runway for somebody obsessed with tokens per second.

The interesting part is the Mia's AI Lab work on top of it. Their recipes run DeepSeek V4.1 Flash and GLM-5.3 Flash on a pair of desk machines, and Omarchy 4.6 will let you pair two machines so neither has to hold the whole model. Frontier class models under a desk, that is the promise. What the article does not give is a single number, no tokens per second, no memory figures, so phenomenal stays a word in a press note for now.

DHH frames this as the next step from the earlier 0xSero sponsorship. Yeah, it is sponsor news dressed as product news, but the engine underneath sounds like it could matter.

So yeah, that's that.

**For my projects:**
- homelab-2nd: Point llm-hub at a TensorFold server as an OpenAI-compatible backend so the Flash models could run near the M1 Air instead of being paid by the token. Would fit if the article gives no tokens per second or memory figures, so whether it actually beats llm-hub on the one machine I have is unproven.

**Spark (homelab-2nd):** A small models_frontend_benchmark run against TensorFold behind llm-hub, so the same prompt set on LiteLLM and on a Zig engine gives me the real numbers the press note skips

## 33. Texo - terminal-based LaTeX CV editor - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/06/documents-image.jpg)
**Project:** [texo](https://github.com/hexaquarks/texo)
**Source:** https://www.linuxlinks.com/texo-terminal-based-latex-cv-editor/ · **Karakeep:** `j1gri89reu9z6sn0jjxl307x`

**In short:** Texo is a terminal TUI in Rust for editing LaTeX CVs, with multiple projects, Tectonic compilation and AI-assisted edits behind an approval step. I read about it and I would say it is a nice little tool, though the CV part alone is not something my projects need.

**Key points:**
- Terminal-based LaTeX CV editor written in Rust, MIT licensed, by Mihail Anghelici
- Manages multiple CV projects with labels for targeting different job applications
- Compiles via Tectonic and processes PDFs with Poppler, with graphical previews in Kitty, Ghostty and WezTerm
- Conversational AI editing that supports OpenAI, ChatGPT/Codex and Anthropic, with review and approval of proposed changes
- Free and open source, runs on Linux and macOS

**Details:** So this is a TUI that keeps the whole CV workflow in one place. You get a sidebar with several document projects, bundled LaTeX templates, syntax highlighting in plain or Vim mode, and a side-by-side PDF preview next to the source. Under the hood it uses Tectonic for compiling and Poppler for PDF work, and in Kitty, Ghostty or WezTerm the preview shows right in the terminal. It is free and open source under an MIT licence and works on Linux and macOS. On top of that the AI part is built the right way, in my opinion. You ask for a change in chat, the model proposes an edit, and you review and approve it before it touches the LaTeX source, plus there is a revision history you can restore. Keeping the human gate there and the source visible is exactly what I want from assistants, and I would say the pattern is the point, so the CV editor is really the wrapper around it.

**For my projects:**
- code-factory: borrow the review-and-approve edit gate with revision history for the Reviewer stage, letting an agent propose diffs in Paperclip that are only applied after approval. Would fit if the workflow is a TUI built around a LaTeX document, so the edit-approval pattern would need to be rebuilt on top of Paperclip before it replaces anything.

**Spark (morning-brew):** a terminal TUI for morning-brew that shows the day's items with side-by-side draft and final text and requires approving each rewrite before it publishes to GitHub Pages

## 34. Jak bezpiecznie przekierować paczkę kurierską na Paczkomat? Więcej kontroli nad dostawą w InPost Mobile, by NieBezpiecznik.pl
![](https://niebezpiecznik.pl/wp-content/uploads/2026/12/inpost_mobile_14-kopia-600x313.jpg)
**Project:** [inpost.pl](https://inpost.pl/przekierowanie-paczki-kurierskiej-w-aplikacji-inpost-mobile)
**Source:** https://niebezpiecznik.pl/post/jak-bezpiecznie-przekierowac-paczke-kurierska-na-paczkomat-wiecej-kontroli-nad-dostawa-w-inpost-mobile/ · **Karakeep:** `wyt0eydqfzi38xkyjhh7h96j`

**In short:** A sponsored piece about redirecting courier parcels to a Paczkomat in the InPost Mobile app, and it reads exactly like one. Yeah, the feature is handy, but this is advertising, not news.

**Key points:**
- InPost Mobile lets you redirect selected courier parcels to a Paczkomat, PaczkoPunkt or a neighbour on the same street, free of charge
- Eligible parcels must fit size A, B or C and weigh no more than 25 kg, and the recipient's phone number is required
- The change happens inside the logged-in app, so no passwords or codes get handed to anyone else
- A cited "E-commerce w Polsce 2026" report says 73% of online shoppers would pick a parcel machine as default delivery, and 85% of those pick InPost
- The article is explicitly marked as sponsored content, and the comment section is already mocking it

**Details:** The core feature is real and sensible: once a parcel is sent, a "Przekieruj" button appears in the app, and if it qualifies you can send it to a locker instead of waiting for a courier at home. The app can also open a locker remotely, extend pickup time or share a parcel with another person. The one security tip worth keeping is that a message about extra charges or confirming data is probably phishing, so check the parcel status in the app itself instead of clicking a link. The top comment goes further and says forward it to CERT and never click, which I would say is closer to right. Beyond that it is 600 words of a sponsor explaining its own app, with a 9.34/10 lecture rating wedged in at the end. So yeah, useful feature, bummer of an article.

**For my projects:** Nothing for my projects, the job is parcel redirection in a mobile delivery app, which is a hosted commercial service I could never run, so it lands on no line of my projects.

**Spark (morning-brew):** the one phishing tip is worth keeping, so the homelab status page checker could also flag suspicious links found in bookmarked delivery and mail forwards, feeding mail-archiver a rule instead of me clicking

## 35. A plugin that makes your agent finish the punch list and leave receipts, by Open-source Projects
![](https://opengraph.githubassets.com/1/orwa-mahmoud/nightshift)
**Project:** [nightshift](https://github.com/orwa-mahmoud/nightshift)
**Source:** https://www.opensourceprojects.dev/post/nightshift · **Karakeep:** `xhcd0t4cn1jjmetm753u7cw3`

**In short:** Nightshift is a plugin for Claude Code, Codex, Cursor and Antigravity that structures agent work into Plan, Execute and Review phases with per-item receipts and a parking lot for defaulted decisions. I would say it looks like a quite good job for unattended runs, though I have not run it myself.

**Key points:**
- A plugin for Claude Code, Codex, Cursor and Antigravity, so it works across tools instead of locking you to one agent
- Three phases: Plan, Execute, Review, with planning done before any code gets written
- Ambiguous decisions get a default answer recorded in a parking lot, so runs keep moving
- Each punch-list item returns a receipt with what was delivered, what was rejected, checks run, evidence, duration and token usage
- A handoff example spans 45 elapsed hours, a Cursor shift picking up where a Claude Code session stopped, ending in 67 merged commits and 57 closed issues
- A later Codex shift completed 11 maintenance items on one branch, one commit per item

**Details:** Nightshift is a plugin that makes an agent finish a punch list and leave receipts instead of a wall of chat. It runs a Plan, Execute and Review flow, and the planning phase front-loads the hard questions like approach comparison, boundaries and what evidence counts, so the agent carries an agreed plan forward rather than improvising. During execution it works every item, and when it hits an open decision it does not stall. So it picks a default answer, records it in a parking lot and keeps going, and you can override later.
The receipts are the point. Each item comes back with what was delivered, what was tried and rejected, which checks ran, evidence, duration and token usage, which makes review much less of a forensic exercise. The project dogfoods itself, and there are example write-ups including a handoff where Cursor resumed a branch ten minutes after a Claude Code session ran out, 45 elapsed hours, 67 merged commits, 57 closed issues. I have not run any of this. Initial feedback from the write-ups is that it works for structured maintenance shifts, though you would want to see what your own run leaves in the parking lot.

**For my projects:**
- code-factory: Point the Reviewer and Verifier stages at Nightshift's per-item receipts so a merge gate reads the evidence and rejected attempts, and read the parking lot for defaults before I approve anything on Paperclip
- agent-fleet: Use the Plan, Execute, Review structure as the format for the ops agents' long unattended jobs, with receipts going to Mattermost instead of a chat wall. Would fit if I would need to confirm the plugin shape fits Hermes profiles and the gateway, since it targets Claude Code, Codex, Cursor and Antigravity.

## 36. A software development methodology your coding agents actually follow, by Open-source Projects
![](https://www.opensourceprojects.dev/images/open-source-logo-830x460.jpg)
**Project:** [superpowers](https://github.com/obra/superpowers)
**Source:** https://www.opensourceprojects.dev/post/superpowers · **Karakeep:** `x3evr7bkvgu2dzyz229yc48z`

**In short:** A methodology, shipped as open source from the obra GitHub account, that is meant to get coding agents to follow a development process instead of freewheeling. The body was not available, so I can only judge it from the title, and I would say the promise is the interesting part, not the proof.

**Key points:**
- It is a software development methodology aimed at coding agents, published on the opensourceprojects.dev blog.
- The candidate link points to the obra/superpowers repository on GitHub.
- No text could be fetched from the article, so pricing, licence, version numbers and the author's background are all unknown to me.
- I cannot say what stages the methodology defines or how it is enforced, because that was in the body and the body is missing.
- Verdict from the title alone: conditional interest, it is either a skill pack that makes agents follow a process or just a README.

**Details:** So this one is awkward, because the article text never arrived and all I have is the title and one candidate link to a GitHub repo. What the title supports is that somebody packaged a development methodology so that coding agents actually follow it, which is the exact problem anyone running a builder stage knows: the agent reads the process doc and then does its own thing anyway. The repo sits under the obra account, and that is genuinely all I can say without inventing facts.

My honest take is that the idea is right and the evidence is absent. A methodology your agents follow is only worth anything if it is concrete: named stages, written checks, something that rejects a bad diff. I would say wait until I can read the actual body before calling it a win.

**For my projects:**
- code-factory: the ADR-093 stage agents could load this methodology as a skill pack, so the Builder and Reviewer follow written process steps instead of freewheeling through their stage. Would fit if the article body never arrived, and I cannot confirm superpowers is a runnable skill pack with checkable stages rather than just a README.

**Spark (code-factory):** euro_rails.skill.md and travel_planner.skill.md are my only two skill files, so I could write a methodology skill in the same shape and bolt it onto the Factory Canary board to see if the stage agents stick to it

## 37. A memory agent that settles contradictions and briefs your agents, by Open-source Projects
![](https://opengraph.githubassets.com/1/moorcheh-ai/memanto)
**Project:** [memanto.ai](https://memanto.ai/start.md), also [memanto](https://github.com/moorcheh-ai/memanto)
**Source:** https://www.opensourceprojects.dev/post/memanto · **Karakeep:** `vs8wrnegnya7lb36nn3nzdwu`

**In short:** Memanto is an open-source memory agent that sits beside your agents, resolves contradictions between what they learn and briefs each one before it acts. A direct rival to Hindsight and honestly the first memory tool I have seen that treats conflict settlement as the whole point, so worth a look.

**Key points:**
- Python package by Moorcheh AI, install with pip install memanto, repo at github.com/moorcheh-ai/memanto, candidate links [1] and [2]
- Claims zero LLM tokens per memory write, so no hidden cost on the write path
- Benchmarks: 83.8% on DolphinBench, 89.8% on LongMemEval, 87.1% on LoCoMo, with a cost chart showing 83.8% for $10.86 against Mem0, Hindsight, Honcho and Supermemory
- 38 integrations, a memanto connect command covering 15 tools including Claude Code, Cursor, Codex and GitHub Copilot, plus an MCP listing
- Runs 100% locally or against Memanto Cloud with a browser approval flow, no key to copy

**Details:** The part I rate is the contradiction problem. Most memory layers are vector stores with a friendly wrapper, they append facts and never reconcile them, so agents drift out of sync and nobody notices until an answer goes weird. Memanto settles conflicts, retires stale knowledge and gives each agent a briefing before it acts, which is a more complete job than just remembering.

The honest benchmark table also helps, accuracy next to cost in one chart rather than accuracy alone. Zero tokens per write and a local mode mean memory does not quietly inflate the bill or leak sensitive context, both sensible. Initial feedback is that it is worth an afternoon of testing.

One doubt, it has to earn its place next to Hindsight, which already runs in my setup today, so the comparison has to be real. It does ship an arXiv paper and the local setup path is in the docs. So yeah, promising.

This one I can call a day on.

**For my projects:**
- agent-fleet: Point memanto alongside Hindsight in the Hermes profiles and let the briefing step feed each agent before it acts, replacing plain appended memory where contradictions settle badly. Would fit if it has to beat or at least match Hindsight in a real side-by-side on my own agent memory before it takes the lane, since the benchmark numbers come only from the vendor's table.

**Spark (agent-fleet):** honcho could borrow memanto's contradiction settlement and benchmark itself against the same LongMemEval and LoCoMo sets to see whether my own memory library can retire stale facts instead of just appending them

## 38. DeepSeek’s production inference framework is now open source, by Open-source Projects
![](https://opengraph.githubassets.com/1/deepseek-ai/deepinfer)
**Project:** [deepinfer](https://github.com/deepseek-ai/deepinfer)
**Source:** https://www.opensourceprojects.dev/post/deepinfer · **Karakeep:** `lga13788qzbksqsr9po60mzf`

**In short:** DeepSeek open-sourced DeepInfer, the inference framework behind its production services, for DeepSeek-V4.1-Flash. It is serious production code, but honestly scoped: no KV cache, no load balancing, and it needs a rack of SM100 or Ascend hardware, so it is a read, not a deploy.

**Key points:**
- DeepInfer is DeepSeek's production inference framework, released open source on December 2, 2026, repo at github.com/deepseek-ai/deepinfer.
- Supports one model only, DeepSeek-V4.1-Flash, and offline inference only.
- Runs on NVIDIA SM100 GPUs and Huawei Ascend 950 NPUs, aarch64 hosts, Linux, GCC 13+, Python 3.12, CUDA 13.2+ or CANN 9.3.
- You must bring your own KV cache system, prefill/decode disaggregation and load balancing across replicas.
- Includes batch-invariant deterministic inference, structured outputs via regex, JSON schema or EBNF grammar, and an async batch scheduler on by default.
- Active maintenance: recent update added fused attention and FP8 einsum output for Ascend 950DT plus decode gains on SM100.

**Details:** So this is the real serving code DeepSeek runs its own APIs on, not a reference demo. The interesting parts are the concrete ones: deterministic sampling with a fixed seq_seed, batch-invariant results so batching stops changing outputs, regex and JSON grammar constraints built into SamplingParams, and a scheduler that overlaps CPU batching with device work.

The catch is the hardware and the gaps. It wants SM100 or Ascend 950 silicon, Linux and CUDA 13.2 or CANN 9.3, so my M1 Max and the k3s cluster are both out. And the README is upfront that KV cache, disaggregation and load balancing are on you, so this is a framework, not a service. I would say worth studying, not worth running.

Even as a read it earns its place, because seeing how a big lab treats determinism and structured outputs as first-class is useful context.

**For my projects:**
- ideogram4-local: Steal the batch-invariant deterministic sampling idea (fixed seq_seed, regex and JSON grammar constraints in SamplingParams) from DeepInfer and wire the structured-output part into ideogram4-local so prompt and schema constraints are first-class in the local generator. Would fit if hardware: it only serves DeepSeek-V4.1-Flash on SM100 GPUs or Ascend 950 NPUs, so the actual serving stack is out of reach for my M1 Max, M1 Air and the k3s cluster.

**Spark (ideogram4-local):** Borrow the fixed seq_seed pattern from DeepInfer and give ideogram4-local reproducible generation, so Matejko can rerun a prompt and get the same image back when checking a changed parameter.

## 39. Open-source NotebookLM alternative that runs locally on your own documents, by Open-source Projects
![](https://opengraph.githubassets.com/1/modsetter/surfsense)
**Project:** [SurfSense](https://github.com/MODSetter/SurfSense)
**Source:** https://www.opensourceprojects.dev/post/surfsense · **Karakeep:** `b4rco5d8factwfrh1idcu610`

**In short:** SurfSense is an open-source NotebookLM-style desktop app that keeps the document index on your own disk, and initial feedback is that it looks like a quiet, quite good job. It does tracked-changes editing on documents, so it is more than another chat-with-your-PDF thing.

**Key points:**
- Free and open source under Apache-2.0, built by the MODSetter team on GitHub.
- Desktop apps for Windows x64, macOS Apple Silicon and Linux (AppImage or deb), plus a Docker self-host path.
- The index stays on your local disk, no account needed, and you pick the model, local or remote.
- Does redlining with tracked changes and comments on documents, and can pull web sources into a page.
- Format-aware processing per document type, a plugins system, UI translated into German, Polish, Japanese and more.
- Has an honest README comparison section against NotebookLM.

**Details:** So the pitch is confidential documents with no cloud: you give it files, a local or remote model of your choice works over them, and the index never leaves your disk. The part I find more interesting than the chat is the editing angle, the demos show tracked changes and comments on a contract, more redlining than summarising, and there is a second flow that adds web sources and builds a page from them. It ships as native desktop apps for Windows, macOS Apple Silicon and Linux, and on top of that a Docker path runs it on a server you reach from any device on your network, updates by running the install script again. Apache-2.0 licence, with visible traction on the repo side.

**For my projects:**
- homelab-2nd: Run the Docker self-host path next to docs-mcp so tracked-changes redlining of indexed manuals sits on top of the documentation index instead of just retrieval. Would fit if the Docker path has no obvious Kubernetes or Flux story with a backup story for the local disk index, so it will not go onto the cluster without a fight.

**Spark (morning-brew):** Feed a day of Karakeep bookmarks into SurfSense's web-sources page flow so a day becomes a citable page with tracked changes before the writer even sees it

## 40. Describe a game, and the agent builds and publishes it, by Open-source Projects
![](https://opengraph.githubassets.com/1/whitetowerai/ohmygame)
**Project:** [ohmygame](https://github.com/whitetowerai/ohmygame), also [ohmygame](https://github.com/WhiteTowerAI/ohmygame)
**Source:** https://www.opensourceprojects.dev/post/ohmygame · **Karakeep:** `b3lffhp49pqa7f4eoce5dvlr`

**In short:** OhMyGame is an open-source desktop app from WhiteTowerAI that turns a written game description into a built, playtested and published web game, with an agent doing design, code, previews and fixes. I like the build-playtest-repair loop, the beta label looks real, but it has no place in my own stack.

**Key points:**
- Desktop app by WhiteTowerAI, currently beta, macOS on Apple silicon and Windows x64 only, no Intel Mac or Linux yet
- Agent drafts a design doc, writes code, runs a live preview, plays the game to check it and tries a fix when it breaks
- Works with Claude Code, Codex, OpenCode or 40+ model providers with your own keys, no per-run credits
- Publishing produces a browser link with multiplayer rooms, sign-in, saves and leaderboards included
- Preinstalled plugins cover Godot, Unity, Unreal, Blender, Aseprite and Tiled; the repo is Apache 2.0 at github.com/WhiteTowerAI/ohmygame
- Windows build is not code-signed yet, so SmartScreen warns on install

**Details:** The pitch is that you describe a game and the agent takes it all the way to a published link. The agent writes the design doc, codes the game, watches it in a live preview on the right of the canvas, plays it, notices what broke and tries a repair. That build, playtest, repair loop is the actual interesting part, so it is more than another prompt-to-code generator. Media of every type, images, 3D, animation, audio, sits on one canvas next to the code, which sounds like a sane answer to a scattered workflow.

It ships without a model, you bring Claude Code, Codex, OpenCode or one of 40+ providers with your own keys, and there is no credit system, which I appreciate. It also runs in reverse over MCP, so your own agent can drive the canvas and playtesting. Publishing bundles the boring multiplayer infrastructure like rooms, saves, sign-in and leaderboards.

Verdict: it is in beta, the README warns about rough edges and the Windows binary is unsigned, so expect wonky. I would say it is worth a download if game building is your thing.

**For my projects:**
- code-factory: borrow its build-playtest-repair loop as a pattern for the Tester, Builder and Verifier stages, with an agent actually running the built thing instead of only reading the diff. Would fit if it is a macOS and Windows desktop GUI for building new games, with no headless or CLI path into the Paperclip driven factory stages.

**Spark (agent-fleet):** an agent-fleet profile that plays the wasm builds of OpenPharaoh and Osiris Web like OhMyGame plays its drafts, files what broke into the Osiris Web board so the playtest-repair loop runs itself

## 41. Orchestrate 100+ coding agents across devices, from phone or desktop, by Open-source Projects
![](https://opengraph.githubassets.com/1/happier-dev/happier)
**Project:** [happier.dev](https://happier.dev/install), also [happier](https://github.com/happier-dev/happier)
**Source:** https://www.opensourceprojects.dev/post/happier · **Karakeep:** `q4ju5qa83vfkq09bt4vf9ug3`

**In short:** Happier is a self-hostable, open source control room for running coding-agent sessions from a phone or desktop, and cross-agent delegation is the part I actually like. Looks like a solid fit for my fleet.

**Key points:**
- Pitched for 100+ coding agents, though most people would start with two or three.
- Supports Claude Code, Codex, OpenCode, Gemini CLI and others, plus any agent speaking ACP.
- Agents can spawn subagents in other tools and you can switch agents mid-session.
- Self-hostable, end-to-end encrypted, MIT licensed, backend you can run yourself.
- Desktop app installs the CLI and daemon for you; macOS, Windows and Linux builds.
- You keep your existing subscriptions and your own hardware, nothing is resold.

**Details:** I only read about this one, I did not install it, so treat this as a judgement from the write-up. The idea is that your Claude Code and Codex sessions stop being islands: a session can hand work between agents, so the reviewer does not have to be the same model as the author, and I would say that pattern is the genuinely useful bit. Everything runs on your own machines with end-to-end encryption, and you approve, steer and commit from wherever you are. The honest caveat in the article is that 100+ agents is a ceiling, and most people start with two or three, so yeah, realistic. MIT licensed, which helps. If the self-hosting path is as smooth as the desktop app sounds, it is worth a try.

**For my projects:**
- agent-fleet: Run happier's self-hosted backend next to the Hermes gateway on the M1 Air, and use cross-agent sessions so the reviewer for an agent's work is a different model than the author.
- code-factory: Use it as the remote approval panel for the factory's reviewer and verifier stages, so I can approve or reject a diff from my phone instead of sitting at the board. Would fit if it has to speak ACP cleanly to the agents Paperclip already drives, and the README section on wiring up an existing agent was truncated in what I could see.

## 42. A Go compiler for microcontrollers, WebAssembly, and command-line tools, by Open-source Projects
![](https://opengraph.githubassets.com/1/tinygo-org/tinygo)
**Project:** [github.com](https://github.com/tinygo-org/tinygo)
**Source:** https://www.opensourceprojects.dev/post/tinygo · **Karakeep:** `cjstvhl5njworhmsqal81jwm`

**In short:** TinyGo is an alternative Go compiler over LLVM that targets microcontrollers, WASM and WASI, and it reuses the standard Go libraries so the source stays plain Go. I read the README and the board abstraction is the good bit, I would say worth a look.

**Key points:**
- Alternative Go compiler built on LLVM, built by the tinygo-org project, GitHub at candidate link [1]
- Supports a long list of microcontroller boards, WASM and WASI targets, and normal CLI tools
- One blink program compiles unchanged to Arduino Uno, Adafruit Circuit Playground Express and Seeed Studio XIAO-ESP32S3, you just change the target flag
- Flashing is one command: tinygo flash -target arduino-uno examples/blinky1
- WASM export via //go:wasmexport, runs on Fastly Compute, Fermyon Spin, wazero, and it also honours GOOS=wasip1 GOARCH=wasm from Go 1.24+
- Runs on Linux, macOS and Windows, with Docker and Nix builds; the README admits WASI tests are not sandboxed, so only run tests you trust

**Details:** TinyGo is not trying to replace the standard Go compiler, it fills the gap the standard toolchain leaves open. The machine package hides the hardware differences, so one LED-toggling program runs on any supported board and flashing is a one-liner, which that is genuinely nice. For the web it compiles to both WASM and WASI, and a single annotated function becomes a .wasm file with one build command.

The honest part I rate: the README tells you plainly that tinygo test under WASI gets read and write access to your host filesystem and is not sandboxed. Yeah, that kind of warning is a good sign about the people behind it.

The embedded side has no job in my projects today, I have no microcontroller firmware to write, so that path is a look and nothing more.

**For my projects:** Nothing for my projects, a compiler for microcontrollers and WASM does no job any of my services does today, as none of them build Go for embedded or wasm targets.

**Spark (code-factory):** untrusted helper tools from the Builder stage could be written in Go, compiled to WASI with TinyGo and run under wazero, so the Verifier and Reviewer stages get code with no direct host access

## 43. 41 Best Free and Open Source Terminal-Based Linux System Profilers - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/09/System-Profilers.png)
**Source:** https://www.linuxlinks.com/best-free-open-source-terminal-based-linux-system-profilers/ · **Karakeep:** `k6mgxjhmqwx3aoi0ooqhlizv`

**In short:** LinuxLinks rounded up 41 terminal-based system profilers for Linux, mostly neofetch clones plus a few real ones like inxi, dmidecode and hwinfo. Verdict: most of it is fetch eye candy, and the few serious tools are ones I already have on any box I care about.

**Key points:**
- 41 free and open source terminal-based profilers, published by LinuxLinks on 2 December 2026
- inxi is listed as a Perl-based CLI system information tool
- dmidecode reports hardware according to the SMBIOS/DMI standard, with dmitui as a TUI version
- Fastfetch is written in C and billed as a speedy fetcher, gpufetch and cpufetch cover CPU and GPU details
- The list leans heavily on neofetch clones: brokefetch, rtfetch, zigfetch, Xfetch and more, written in Rust, Zig, Go and POSIX sh

**Details:** So this is a roundup of 41 profilers, and the honest read is that maybe five of them do real work. inxi, dmidecode, hwinfo and CPU-X tell you what hardware is actually in a machine, and that matters when you are remote and cannot open the case. The other thirty-something are neofetch derivatives with pride flags, anime art and one written in Zig, so mostly terminal decoration. Unfortunately the article gives no benchmark numbers and no comparison beyond its ratings chart, so you would have to try them yourself to separate the useful from the pretty. I would say skim it for dmidecode and inxi and ignore the rest. So yeah, that's that.

**For my projects:**
- homelab-2nd: Run dmidecode or inxi on each k3s worker and feed the hardware inventory into host-watch, so the status page can show what is actually in each node without SSHing around

**Spark (homelab-2nd):** host-watch could pull inxi output per node and flag when hardware differs across the three workers, so a drifted DIMM or a downclocked CPU shows up in the dashboard without opening a shell

**Projects:**
- [inxi](https://smxi.org/): Inxi smxi sgfxi svmi rbxi :: home page.
- [neofetch](https://github.com/dylanaraps/neofetch)
- [dmidecode](https://www.nongnu.org/dmidecode/): Dmidecode.
- [hwinfo](https://github.com/openSUSE/hwinfo): Hardware information tool. Contribute to openSUSE/hwinfo development by creating an account on GitHub.
- [Fastfetch](https://github.com/fastfetch-cli/fastfetch): A maintained, feature-rich and performance oriented, neofetch like system information tool. - fastfetch-cli/fastfetch.
- [CPU-X](https://github.com/TheTumultuousUnicornOfDarkness/CPU-X)
- [gpufetch](https://github.com/Dr-Noob/gpufetch): Simple yet fancy GPU architecture fetching tool. Contribute to Dr-Noob/gpufetch development by creating an account on GitHub.
- [screenFetch](https://github.com/KittyKatt/screenFetch): Fetches system/theme information in terminal for Linux desktop screenshots. - KittyKatt/screenFetch.

## 44. I didn't expect this from Amazon, by Better Stack
![](https://i.ytimg.com/vi/o2_b6GoknPw/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=o2_b6GoknPw · **Karakeep:** `xkg5gwka2cc6zd1imn40due4`

**In short:** Amazon's new open model Ergo (1.1T MoE, 55B active) is about a generation behind the frontier but costs a sixth of Opus and runs twice as fast. For me it's a decent cheap coder via API, never something to host myself.

**Key points:**
- 1.1T parameter mixture-of-experts model with 55B active per token; download is 626GB and self-hosting needs about 980GB of GPU memory.
- Third-party Artificial Analysis puts it at 38 on the intelligence index, second among open models behind Kimi at 47, Opus 5.5 sits at 59.
- Amazon's own numbers are mostly on internal benchmarks; on public ones like Terminal Bench Kimi K3.1 Pro beats it.
- Measured run cost is about $1.67 per task, roughly six times cheaper than Opus 5.5 at $10 and half of Kimi at $3.68.
- API pricing is $1 per million input and $3 per million output tokens; measured around 164 tokens per second, not Amazon's claimed 400.
- Text only, so it cannot look at screenshots of what it built; it came fifth in three blind UI tests but was quickest in two of them and cheapest overall at under $1 for all three runs.

**Details:** So Amazon quietly released an open model and the honest read is that it is a generation behind the frontier, but for an open model that is actually a win, and the benchmarks from Amazon's own charts deserve a squint because three of its four wins are on Amazon's internal tests. On third-party numbers it sits with the smaller cheap closed models like GPT 6.1 Terra and Haiku 5.5, well behind Opus and Kimi.

The real pitch is cost and speed. Six times cheaper and almost twice as fast as Opus on the measured numbers, with a dashboard built in five minutes for 33 cents, and a web site that passed all 21 checks. The weird part is that it scored lowest of seven models on the dashboard test yet ranked third in taste, so honestly the UI judging is vibes. It is text only, which matters for any frontend loop where you want the model to look at what it made.

As a cheap builder model for small jobs I would say it is worth a try. Self-hosting it is not happening anywhere near my machines, so that is a 980GB bummer.

**For my projects:**
- agent-fleet: Put Ergo behind llm-hub as a cheap text-only builder model for small code-factory tasks, so jobs that today run on expensive frontier tokens route to it first

**Spark (morning-brew):** Point the morning-brew writer call at Ergo through llm-hub next to the current writer and compare its digests after the same lint, to see if a sixth of the price survives

## 45. smenu - interactive terminal selection filter - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2018/01/Nut_April_13.jpg)
**Project:** [smenu](https://github.com/p-gen/smenu)
**Source:** https://www.linuxlinks.com/smenu-interactive-terminal-selection-filter/ · **Karakeep:** `xxrwjq2e551t597h40flb755`

**In short:** smenu is a terminal selection filter by Pierre Gentile that turns piped text into an interactive menu. I read this as a nicer fzf rival, and for my shells I would say it is a little bit wonky, but yeah, it works.

**Key points:**
- Written in C by Pierre Gentile, free and open source
- Licensed under Mozilla Public License v2.0
- Runs on Linux, macOS and FreeBSD
- Supports single and multiple selection, tag and pin modes, and rectangular block selection
- Fuzzy, substring and prefix search, plus regex include and exclude filters
- Draws at the cursor without clearing the terminal

**Details:** So smenu sits in a pipeline, reads stdin or a file, and shows a navigable window with column, tabular and line layouts. It has mouse support, vi keys, truecolour, UTF-8, and regex substitutions for the displayed text, so it goes well past plain fuzzy finding. The selection window opens at the cursor and leaves the rest of the screen alone, which is a nicer touch than most full-screen menu tools manage.

It is clearly aimed at shell scripts and admin one-liners, and LinuxLinks lists fzf, percol and pdmenu as related tools. Compared with fzf it trades raw simplicity for structure: quoted strings, custom delimiters, word and row selection. The feature list is long and the C codebase keeps it small, but I have not run it, so I would say try fzf first and add this if a script needs finer selection control. So yeah, that's that.

**For my projects:** Nothing for my projects, smenu does interactive selection in shell one-liners and scripts, and none of the project lines has that job; my work happens in boards and services, so a terminal menu filter has nothing to replace.

**Spark (agent-fleet):** devtooling-cli could embed a smenu-style interactive picker so its small tools get selectable menus instead of positional arguments

## 46. Increasing Lab Efficiency with an Open Source LIMS - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2020/09/modern-laboratory-interior.jpg)
**Source:** https://www.linuxlinks.com/lims/ · **Karakeep:** `u9gay3af3ok2qpd1g4e87v10`

**In short:** A LinuxLinks roundup of ten free and open source LIMS platforms for laboratories, from eLabFTW to OpenSpecimen. I would say it's a solid list, but it is lab software and none of it has a job in my projects.

**Key points:**
- Roundup published 2 December 2026 by Steve Emms on LinuxLinks
- Ten open source LIMS options, all free and open source only
- eLabFTW is an electronic lab notebook manager for research teams
- SEN AITE is described as an enterprise open source laboratory system
- OpenELIS targets resource-constrained laboratories, iSkyLIMS manages next generation sequencing workflows
- No versions, prices or benchmarks are given, it is a ratings chart piece

**Details:** The article is a roundup of open source LIMS software, meaning systems that manage samples, workflow automation, resource planning and reporting for analytical, QA and research labs. LinuxLinks lists ten options: eLabFTW, SENAITE, OpenMRS, Bika LIMS, Occhiolino, OpenELIS, MISO, OpenSpecimen, iSkyLIMS and Sequencescape, and only free and open source software made the cut. The claimed benefits are the usual enterprise ones, higher productivity, better data quality, faster turnaround, and the piece even admits picking one is hard because vendors use the same terms for very different systems, which is honest at least. Beyond a ratings chart and one sentence per project there is not much here. So yeah, it read like a table of contents, no depth on install pain or backup story, which is exactly what I judge server software by. As lab sample tracking there is nothing in my homelab that does that job, and my samples are guitar riffs and bookmarks, so I would say it's not worth it for me. So yeah, that's that.

**For my projects:** Nothing for my projects, a LIMS tracks lab samples and workflows, and no service in my homelab does that job or wants to start.

## 47. TrguiNG - remote graphical interface for Transmission - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2024/11/028-distribution-network.png)
**Project:** [TrguiNG](https://github.com/openscopeproject/TrguiNG)
**Source:** https://www.linuxlinks.com/trguing-remote-graphical-interface-transmission/ · **Karakeep:** `spfcudvr5i75u0q56isg9tpf`

**In short:** TrguiNG is a remote GUI for the Transmission daemon, in TypeScript and Rust under AGPLv3, and it looks like a quite good job. Only catch is my arr-stack runs qBittorrent, so it would need a swap of the downloader itself.

**Key points:**
- Desktop app and web interface alternative for controlling a local or remote Transmission daemon, it does not transfer torrents itself
- Written in TypeScript and Rust by OpenScopeProject contributors, a reimplementation of Transmission Remote GUI
- Free and open source, GNU Affero General Public License v3.0
- Connects to multiple Transmission servers in separate tabs, creates torrents with multithreaded hashing, supports labels, bandwidth groups and sequential downloading
- Runs on Linux, macOS and Windows

**Details:** TrguiNG is a remote graphical interface for Transmission, so the daemon runs on a headless box or NAS and this thing talks to it. It comes in two shapes, a standalone desktop app with tabs for multiple servers, and a web interface served straight from Transmission's existing endpoint. Yeah, nothing to install server side beyond ticking the right box.

The feature list is solid for a downloader controller: advanced filtering and search, multiple magnet links in one go, renaming torrents before they hit the queue, support for Transmission labels and bandwidth groups, per torrent peers and trackers, priorities and transfer settings, plus dark and light themes and keyboard shortcuts. So it covers everything I actually do with qBittorrent's web UI today. Sequential downloading is there too where the daemon supports it.

I would say it does its one job well and stays small. The only weird part is that it locks you to Transmission when my arr-box runs qBittorrent, so adopting it means changing the downloader too. That's much for a GUI swap.

So yeah, that's that.

**For my projects:**
- homelab-2nd: Swap qBittorrent in the arr-stack for a Transmission daemon behind the same Tunnel and control it with TrguiNG's web interface instead of the Qt web UI. Would fit if the arr-box runs qBittorrent today, so the downloader itself would have to be replaced, which is much for a GUI swap.

**Spark (homelab-2nd):** a tiny Paperclip task that proves a restore of an in-flight torrent queue from the OMV backups, so the downloader swap also closes part of the restore-proof gap

## 48. Laravel Rust Has Landed And It's Fast (Explained in 5 minutes), by Better Stack
![](https://i.ytimg.com/vi/H1gjLXiL998/maxresdefault.jpg)
**Source:** https://www.youtube.com/watch?v=H1gjLXiL998 · **Karakeep:** `k8cmdbcen7vdgk5a0i9sse0x`

**In short:** Laravel has a Rust rewrite, same routes and queries with typed models and async await, claimed 18x faster at peak. I read about it, I did not run it, and honestly it sounds impressive but beta and Rust, so for now it's a curiosity.

**Key points:**
- Laravel Rust is a new version of the PHP framework written in Rust, by Taylor Otwell, free and MIT licensed, still beta with stable promised in about six to eight weeks.
- Their own benchmark: 1700+ requests per second on one CPU versus 97 for Laravel PHP, while using about 4% CPU against PHP's 52%, and a barebones Rust framework reached 1600.
- Build time in Rust is about three minutes fresh against 27 seconds for PHP, but incremental rebuilds on Taylor's MacBook are around a second.
- The top contributor on GitHub is an AI coding agent called Amp with 1800 commits, against Taylor's 553, with every agent commit co-authored by him.
- No Blade templates, so pages go React, Vue or Svelte, and database migrations only go forward with no rollbacks yet.

**Details:** The pitch is honest about both halves. Taylor says almost all their code is now written by AI agents, and Rust's compiler catches agent mistakes before they ship, which is a real argument so I can't argue with it. On the benchmark he is clear that most of the speed comes from Rust itself, a barebones Rust framework scored 1600 against 1700, and at normal traffic the two versions answer about as fast. So the win is CPU headroom, not latency, and the test app was tiny with 200 records in it.

The Amp numbers are the part I find most interesting. An AI agent as top contributor with 1800 commits, a human co-authoring all of it, and Taylor saying he steered every API name by hand. That matches how I want my factory to work, builder does the churn, merge stays human. The framework itself I won't run, my projects have no PHP web app in them, and a beta framework with no rollback migrations is not going near the k3s cluster. So yeah, impressive, but a curiosity for me this time.

**For my projects:** Nothing for my projects, it is a PHP web framework rewrite and no line of my projects runs a PHP web app, so there is no job it would replace in the k3s cluster.

**Spark (code-factory):** borrow the Amp pattern: the Builder stage agent commits carry a co-author trailer and a Paperclip check counts agent versus human commits per order, so the Reviewer sees the churn ratio before the merge

## 49. postcss-value-parser - CSS value parser - LinuxLinks, by LinuxLinks
![](https://www.linuxlinks.com/wp-content/uploads/2025/11/059-css.png)
**Project:** [postcss-value-parser](https://github.com/postcss/postcss-value-parser)
**Source:** https://www.linuxlinks.com/postcss-value-parser/ · **Karakeep:** `gd8emg1cjjpkuugw1b4vu7ng`

**In short:** A small MIT-licensed JavaScript library that turns CSS declaration values into a node tree you can walk and edit. It does its one job, so a solid little tool, just nothing my projects currently need.

**Key points:**
- JavaScript library for parsing CSS declaration values and at-rule parameters
- By Bogdan Chadkin and contributors, MIT licence
- Repo at github.com/postcss/postcss-value-parser
- Handles words, strings, functions, comments, whitespace and separators, including nested functions
- Keeps source index info, formatting and whitespace, and flags unclosed strings, comments and functions
- Free and open source

**Details:** The idea is simple: a CSS value like a background declaration mixes keywords, numbers, units, functions and strings, and treating that as plain text gets messy fast. postcss-value-parser splits it into identifiable nodes, so you can traverse them, tweak individual nodes, and serialise the tree back into CSS. It even preserves whitespace and source positions, which is the fiddly part most hand-rolled parsers skip.

It is a dependency for other PostCSS plugins as much as a tool in itself, so the audience is people writing CSS transformations or analysis tools. It has clearly been around the block, and the feature list is boring in the good way. Nothing to run here, no version numbers or releases in the article, so I would treat it as a building block, not a product. So yeah, a quiet library quietly doing the hard part.

A library like this is software I could pull into a repo, but no project of mine has a job anywhere near CSS parsing, so I would say it's not worth a slot.

**For my projects:** Nothing for my projects, a CSS value parser is a library, but no project of mine writes, transforms or analyses CSS, so the job does not land.

## 50. Kick a Hacker Off Your Network (Cisco ACL in 30 Seconds), by NetworkChuck
![](https://i.ytimg.com/vi/t_d8upMZmWE/maxresdefault.jpg)
**Source:** https://www.youtube.com/shorts/t_d8upMZmWE · **Karakeep:** `in83whmp2anoqghvk0nxjhmt`

**In short:** A NetworkChuck short demoing a basic Cisco access list in Boson NetSim, really an ad for a 25% off CCNA lab sale, and honestly it is just exam prep marketing.

**Key points:**
- The demo blocks one attacker IP with a two-line access list: deny the address, permit everyone else.
- The ACL is applied to the port facing the office and the router counts every dropped packet.
- Boson NetSim is the lab software used, and it is 25% off in the Boson Cert Before Christmas sale.
- The sale runs through December 11th and access lists are a common CCNA exam topic.

**Details:** The setup is plain old networking 101: a hacker sitting on the subnet pinging a server, a router with an access list that denies his address and lets the employees through, then the router dropping his packets and counting each one. Two lines of config and the guy is out of luck.

But that is the whole demo, the rest of the short is a sales pitch for Boson NetSim at 25% off in a Christmas sale through December 11th, aimed at people studying for the CCNA before the exam revision. The advice itself, learn netwoking by breaking stuff in a lab, is fair, and I would say the technique is sound, though I only know it from the video.

**For my projects:** Nothing for my projects, it is exam prep marketing for a network lab simulator, not software I could run, and per-IP ACL blocking is a job my Cloudflare Tunnels and oauth2-proxy edge already handle differently.

**Spark (homelab-2nd):** a tiny homelab security board item to set a default-deny NetworkPolicy per public service, the Kubernetes cousins of those two-line ACLs, on the homelab-2nd board
