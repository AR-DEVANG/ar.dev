---
id: triad-phase-1
order: 1
title: "Triad Phase 1: one dog, one drone, one clock"
land: triad
status: proposal ready, field permission requested next
fields: [AI, SD, SC]
one_line: A 12-week field study that measures how a dog responds to a thermal search drone, with dog, drone and handler recorded on one clock.
open_questions:
  - Are the stop rules right? Three stress signs in 30 seconds is this study's own threshold, not a published one.
  - Can low-cost parts hold dog, drone and handler events within 100 ms of each other in the field?
  - Does the drone emit near 40 kHz, inside dog hearing, as two other DJI aircraft have?
  - What would make a Search Twin replay readable to a SAR handler without explanation?
  - Which behaviours should the coders log, and how should second-coder agreement be judged?
dream_it: If every working dog had a measured drone-tolerance profile, what would teams do differently?
build_it: You fly drones or handle working dogs. What would you add, measure or change in the session ladder?
break_it: What makes this study unsafe for the dog, uninformative, or unrepeatable?
looking_for:
  - A board-certified veterinary behaviourist or certified behaviour consultant to review the protocol
  - A SAR K9 handler in Georgia to read the replays
  - A university lab for animal-research review and a second video coder
  - Phase 2 teams that run both K9 units and drones
  - Funding for Phase 1, or one line of it
not_in_scope: Training advice for a specific dog. Anything that removes the handler's right to stop a session.
updated: 2026-11-17
---

# Triad Phase 1: one dog, one drone, one clock

Search teams now fly thermal drones over the ground their dogs are working. A US drone maker says agencies are adding drones faster than they are adding drone training to their K9 programmes. **Nobody measures what the drone does to the dog.**

Triad records the handler, the dog and the drone on one clock. Phase 1 is a 12-week study with my own dog, Maverick, at a county drone field in Forsyth County, Georgia. It produces:

1. A noise map, in the range dogs hear, for one search drone.
2. A drone-tolerance profile for one dog, with every stop logged.
3. A low-cost, open sensing stack on one clock, built on sudo_solder's MIT-licensed radar projects.
4. **Search Twin v0:** a replay of a joint dog-and-drone find.

| | |
|---|---|
| Design | Single subject, no-drone baseline, stepwise exposure from the drone on the ground to a joint drill |
| Questions | Q1 exposure · Q2 response · Q3 acclimation · Q4 one clock · Q5 Search Twin v0 |
| Welfare | Stop rules set before Step 1 and reviewed by a behaviour professional; the handler can stop any session; no aversive tools |
| Budget | $20,843 including 10% contingency; every line cites a dated quote |
| Open by default | Method, sensor code and anonymised data released at the end |

**Read the full public cut:** [PROPOSAL.md](PROPOSAL.md), with 68 sources in [SOURCES.md](SOURCES.md). The partner ask and the market and pricing sections are left out.

**Nothing has been flown yet.** Flights wait for written county permission for Part 107 research flights (the field is posted as recreational-only), a remote pilot certificate, registration and insurance.
