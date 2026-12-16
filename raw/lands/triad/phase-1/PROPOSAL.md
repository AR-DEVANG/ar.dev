# Triad Phase 1: measuring how a dog, its handler and a search drone work as one team

*Public cut of the research proposal, 17 November 2026. Nothing in it has been flown yet. The partner ask, market and pricing sections are not included. Sources: [SOURCES.md](SOURCES.md).*

## The problem: drones reach search teams before the dogs are ready for them

Search teams now fly thermal drones over the same ground their dogs are working. The two sensors are meant to help each other, but nobody measures whether the drone helps or hurts the dog, and no record puts the two on one map.

### Drone adoption is outrunning dog training

Skydio, a US drone maker selling to public safety, put it plainly in October 2026: *"Agencies are adding drones to tactical operations faster than they're adding drone training to their K9 programs."* It names the failure: *"A dog that startles at an unfamiliar aircraft mid-search can lose focus, break off a track, or alert incorrectly,"* and says it is now building a formal curriculum for integrating its R10 and X10 drones with K9 operations [[1](SOURCES.md#1)]. A 2025 review of animals and autonomous machines reports that dogs *"often respond with distress when encountering drones at close range, reacting with avoidance, barking, or aggression"* [[2](SOURCES.md#2)].

### Search teams already join the two by hand

One wilderness SAR practitioner describes the loop: *"If the drone detects a heat signature in a specific area, we direct K9 teams there. If a dog alerts in a direction, we fly the drone that way"* [[3](SOURCES.md#3)]. Neither signal is proof on its own. *"A heat signature is information, not confirmation,"* and at a NIST search-and-rescue drone competition, hot and humid conditions made people hard to pick out on thermal alone [[4](SOURCES.md#4)]. A dog's alert is the same kind of evidence. The value is in fusing the two, on one clock.

### The dog's record already matters to buyers

FEMA's Urban Search and Rescue system certifies its canine teams nationally. A dog must be at least 18 months old to attempt the test, and teams must recertify every three years. As of March 2020 the system had 284 live-find canine teams and 90 human-remains teams, with at least four canine teams on each 70-member Type 1 task force [[5](SOURCES.md#5)]. A measured drone-tolerance record is the kind of evidence such a programme could add to a dog's file.

> **The gap this study fills.** No published, per-dog measurement of how a working dog responds to a specific drone at specific distances, and no low-cost way to record dog, drone and handler on one clock in the field. Phase 1 builds and tests both, on one dog, before scaling to working teams.

## What has been shown, and what is missing

| Who | What they showed | What it leaves open |
|---|---|---|
| SSCI for DARPA, with FEMA's Missouri Task Force One, July 2020 | A UAV commanded a search dog directly through an electronic vest that broadcast audio commands, *"without need for intervention or direction from the canine's handler"* [[6](SOURCES.md#6)] | A demonstration, not a product. No record of how the dog was acclimated to the drone |
| North Carolina State University (Bozkurt lab), 2022 | A harness measuring heart rate, activity and skin temperature, plus aerial tracking, described as a *"dog-human-drone triad system"*; two trained dogs, nine scent-detection tasks [[7](SOURCES.md#7)] | Research prototype on two dogs. The word "triad" is theirs first: this proposal cites it and seeks to build on it |
| KHAIT, ACM IUI 2025 (Virginia Tech and partners) | A dog-mounted AI camera with handler augmented reality cut average survival allocation time by 22% [[8](SOURCES.md#8)] | No drone layer and no incident record |
| Skydio, October 2026 | K9 acclimation sessions and a curriculum in development for its own drones [[1](SOURCES.md#1)] | Tied to one airframe. No published per-dog measurement |
| sudo_solder (open source), 2025–2026 | Low-cost ESP32 radar, LiDAR and LoRa nodes that stream to a handheld over Wi-Fi or LoRa, all MIT-licensed [[9](SOURCES.md#9)] | A hobby stack with no drones and no field validation. This study uses it as the ground-sensing layer |

## Phase 1 research questions

Phase 1 is a method-and-instrument study on one dog. It does not try to prove anything about dogs in general; it tests whether the measurements work, so Phase 2 can run them on working SAR and police dogs.

| # | Question | Measured output | Pass mark for Phase 1 |
|---|---|---|---|
| Q1 | **Exposure.** What sound does the drone put into the range dogs hear, at search distances and altitudes? | Sound level by frequency band, up to the ultrasonic range, against distance and altitude | A repeatable noise map for one airframe at 3 or more altitudes |
| Q2 | **Response.** How does the dog's behaviour change with drone distance and altitude, and how fast does it recover? | Coded behaviour (orienting, startle, stress signals, task interruption), recovery time, recall time | A distance-response curve with recovery times for each step |
| Q3 | **Acclimation.** Does a marker-based, step-by-step exposure protocol reduce the response across sessions? | The same measures, session over session | A trend across 8 or more sessions, with every stop logged |
| Q4 | **One clock.** Can dog, drone and handler events be time-stamped together with low-cost parts? | Measured offset between streams against a shared reference event | Offset at or under 100 ms *(ASSUMPTION: target chosen, not sourced)* |
| Q5 | **Search Twin v0.** In a find game, can the drone's thermal coverage and the dog's track be replayed on one map? | One replay per drill; time to find with and without the drone (descriptive only) | 3 or more replays that a SAR handler can read without explanation |

## Site and team: Forsyth County, Georgia

The study runs at the county drone field, in Class G airspace, with written county permission for research flights.

| Fact | Detail |
|---|---|
| Field | Forsyth County Parks & Recreation drone flying field at the future site of Denmark Park, 500 Windy Hill Drive, southwest Forsyth County. Approved 5–0 by the county commission in 2021 [[10](SOURCES.md#10), [11](SOURCES.md#11)] |
| Published rules | *"The field is limited to recreational drone use only"*, open Wednesdays, Saturdays and Sundays, 10 a.m.–5 p.m. from November to April [[10](SOURCES.md#10)]. The county also says it gives *"our public safety personnel a location to train with their drones"* [[11](SOURCES.md#11)] |
| Airspace | An FAA airspace query at the field returns only Class E starting at 1,200 ft and Class A above, so flights below 400 ft are in Class G. No UAS Facility Map grid covers the point [[12](SOURCES.md#12)]. Part 107 requires FAA authorization only in Class B, C or D airspace or a Class E surface area, so no LAANC request is needed here [[13](SOURCES.md#13)] |
| Local precedent | In 2024 the Forsyth County Sheriff's Office found a missing man *"using drones, K9 units and nearly 100 deputies, firefighters and other public safety personnel"* [[14](SOURCES.md#14)]. The dog-and-drone search this study measures already happens here |

> **Permission needed before any flight.** Research flights for an organisation are not recreational: the recreational exception covers aircraft *"flown strictly for recreational purposes"* [[15](SOURCES.md#15)], so this study flies under Part 107. Because the field is posted as recreational-only, Phase 1 needs a written facility-use agreement from Forsyth County Parks & Recreation. Georgia preempts local drone rules but lets a county govern launch and landing on its own property [[16](SOURCES.md#16)].

### Team

| Member | Role in Phase 1 | Status |
|---|---|---|
| **Devang Chawhan**, founder | Principal investigator, drone pilot, data and software (sensor nodes, clock, replay) | Part 107 certificate to be obtained before any flight (budgeted) |
| **Maverick**, male Golden Retriever, about 14 months old | Study dog. Devang's own dog, trained with reward-based markers (READY?, YES, NOPE, DONE) and food rewards. Not SAR-trained and never flown near | Owner consent is Devang's own. Veterinary check before the first session |
| Veterinary behaviourist or certified behaviour consultant | Reviews the protocol and stop rules before Step 1; reviews coded video after Steps 3 and 5 | To recruit |
| Georgia SAR K9 handler | Advises on the find game and reads the Search Twin replays (the Q5 pass mark) | To recruit |

## Equipment: the state of the art, and what can be bought in the US

DJI's Matrice 5T is the strongest SAR drone on paper, but it cannot be sold new in the US. Phase 1 budgets the Matrice 4T, which can, and keeps the method independent of any one airframe.

|  | Matrice 5T: state of the art | Matrice 4T: budgeted |
|---|---|---|
| Released | 5 Nov 2026 [[17](SOURCES.md#17)] | 8 Jan 2025 [[18](SOURCES.md#18)] |
| Thermal camera | Native 1280×1024 [[17](SOURCES.md#17)] | Native 640×512; 1280×1024 in high-res mode [[19](SOURCES.md#19), [18](SOURCES.md#18)] |
| Other sensing | LiDAR, mmWave radar and vision sensing; LiDAR range 110 m [[17](SOURCES.md#17), [20](SOURCES.md#20)] | 16× optical (112× hybrid) zoom; laser rangefinder to 1,800 m [[19](SOURCES.md#19)] |
| Flight time, weight | Up to 59 min; 2,239 g [[17](SOURCES.md#17), [20](SOURCES.md#20)] | 49 min; 1,219 g [[19](SOURCES.md#19)] |
| Search features | Detects over 20 target types; operators can search with text and image prompts in DJI Pilot 2 [[17](SOURCES.md#17)] | Smart detection of vehicles and vessels [[18](SOURCES.md#18)] |
| US status | Spec sheet lists no FCC power figure; *"U.S. pilots won't be able to buy it through the regular domestic market"* [[20](SOURCES.md#20), [21](SOURCES.md#21)] | Spec sheet lists FCC transmission figures and US dealers sell it new [[19](SOURCES.md#19), [22](SOURCES.md#22)], consistent with authorization before the cut-off; previously authorized models can still be imported, sold and used [[23](SOURCES.md#23)] |

### Why the US market splits here

1. **FCC Covered List, 22 Dec 2025.** The FCC added *"UAS and UAS critical components produced in a foreign country"* to the Covered List, so new foreign-made models cannot receive equipment authorization [[24](SOURCES.md#24)]. The FCC states this *"does not prohibit the import, sale, or use of any existing device models the FCC previously authorized"* [[23](SOURCES.md#23)], and has extended support waivers for those models until at least 1 Jan 2029 [[25](SOURCES.md#25)]. Drones on the Blue UAS Cleared List are exempt until 1 Jan 2028 [[26](SOURCES.md#26), [27](SOURCES.md#27)].

1. **A pending proposal could end new Matrice 4T sales.** In July 2026 the FCC proposed to *"prohibit the continued importation and marketing of any previously-authorized military-grade UAS"*, a definition that includes drones with thermal-imaging sensors; it would not affect drones already bought [[28](SOURCES.md#28)]. No final order had been found by 17 Nov 2026. Buying the airframe early in Phase 1 removes this risk for the study.

1. **Federal grant money cannot buy or fly DJI.** Since 22 Dec 2025, under the American Security Drone Act, federal grant funds may not be used to procure or operate drones from covered foreign entities [[29](SOURCES.md#29)]. Many public-safety partners fly on grant-funded fleets, so Phase 2 adds a Blue UAS airframe and repeats the noise map.

### Ground sensing: built on sudo_solder's open-source radar stack

sudo_solder (GitHub *Stevee87*) publishes low-cost ESP32 radar, LiDAR and LoRa projects, eight of nine repositories under the MIT licence [[9](SOURCES.md#9)]. His October 2026 NW Radar project links up to three RD-03D radar nodes to one display over Wi-Fi, and its authors call it a system *"for under $100"* [[30](SOURCES.md#30)]. Phase 1 reuses that pattern with a laptop as the receiver.

| Part | Job in the study | Limit to design around |
|---|---|---|
| 3 × RD-03D 24 GHz radar on XIAO ESP32-S3 nodes [[31](SOURCES.md#31)] | Track the dog and the hidden helper on the ground during the find game | Detects only moving targets, at most 3 at once; rated to 8 m, expect 5–7 m [[31](SOURCES.md#31), [32](SOURCES.md#32)] |
| MR60BHA2 60 GHz breathing module [[33](SOURCES.md#33)] | Confirm a hidden helper who is lying still, which the 24 GHz radar cannot see | Short range; the sensor must be still |
| Wio Tracker L1 Pro, GNSS + LoRa [[34](SOURCES.md#34)] | Dog collar node and base; GNSS time stamps every packet at the source | Must run US 902–928 MHz firmware [[35](SOURCES.md#35)] |
| Wi-Fi access point + UDP, one port per stream [[36](SOURCES.md#36)] | Carry high-rate sensor data to the laptop | Range of tens of metres |

## Method: one dog, one drone, one clock

### Design

A single-subject design with a no-drone baseline and stepwise exposure, replicated across distances and altitudes. The dog is his own control. One dog cannot show what dogs in general do; it can show whether each measure is reliable, safe and cheap enough to run on working teams in Phase 2.

### Session ladder

Each step must pass, with the dog working normally, before the next. A stop moves the next session one step back. All flights are in daylight, in good weather, inside the county field's rules and Part 107.

| Step | Condition | What is logged |
|---|---|---|
| 0 | Baseline, no drone (2 sessions) | Recall time, down-stay at distance, marker-to-response time, a find game with a hidden helper |
| 1 | Drone on the ground, motors off, then idling | Orienting, approach or avoidance, recovery time |
| 2 | Hover far out: 60 m away, about 60 m up | Behaviour codes, noise at the dog's position |
| 3 | Step closer: 45 m, 30 m, then 15 m slant distance, never lower over the dog | The same, per step; the distance at which behaviour first changes |
| 4 | Find game under a hovering drone | Time to find, quality of the alert, interruptions |
| 5 | Joint drill: the drone flies a thermal grid while the dog searches for a hidden helper | Which body finds the helper first; the combined replay (Search Twin v0) |

### Measures

| Measure | Instrument | Why this instrument |
|---|---|---|
| Noise in the range dogs hear | Echo Meter Touch 2 PRO (384 kS/s) and two AudioMoth recorders at the dog's position; Type 2 sound level meter with calibrator for the audible band | Dogs hear to about 45 kHz [[37](SOURCES.md#37), [38](SOURCES.md#38)]. A 2021 method for matching drone noise to animal hearing recorded only up to 20 kHz [[39](SOURCES.md#39)], yet a small DJI drone's motors produced pulsing noise centred near 40.5 kHz [[40](SOURCES.md#40)], and another DJI aircraft carries a sonar that emits 40 kHz pulses [[41](SOURCES.md#41)]. Whether the Matrice 4T does is measured, not assumed |
| Propeller condition | Standard against low-noise propellers [[42](SOURCES.md#42)] | Noise and aircraft size drive animal reactions in the drone-disturbance literature [[43](SOURCES.md#43)] |
| Drone position | Aircraft flight logs | Altitude and distance to the dog, per second |
| Dog position | GNSS + LoRa collar node | The same clock as every other stream |
| Heart rate | Polar H10 on a dog chest strap | A Polar chest-strap monitor tracked ECG closely in dogs (r = 0.99 standing, 0.97 trotting) [[44](SOURCES.md#44)] |
| Behaviour | GoPro and drone video, coded against a written list of behaviours by two coders | Agreement between coders is reported, so the codes can be trusted in Phase 2 |
| Handler markers | Audio, auto-tagged (READY?, YES, NOPE, DONE) | Turns each session into data without changing how the handler trains |

> **Stop rules (set before Step 1, reviewed by a behaviour professional).** The handler stops the session at once on any of: a very low, crouched posture, which signals intense acute stress [[45](SOURCES.md#45)]; an attempt to escape; refusal of food; or three or more stress signs within 30 seconds from the AVSAB list, such as lip licking, yawning, lowered tail, lifted front paw or panting [[46](SOURCES.md#46)] *(ASSUMPTION: the three-signs-in-30-seconds threshold is this proposal's, not a published one)*. After any stop, the dog rests until heart rate is back at its session baseline, and for at least 10 minutes *(ASSUMPTION: minimum rest set by this proposal)*. The next session restarts one step back. No aversive tools are used.

## Budget: $20,843 for 12 weeks

The drone is a third of the budget and travel just over a fifth. Every priced line is a quote read on 17 November 2026; lines without a quote are marked as assumptions. Founder time, the laptop and the dog are contributed in kind and not charged.

| Line | Qty | Unit | Total | Source |
|---|---|---|---|---|
| Matrice 4T combo: aircraft, RC Plus 2, 1 battery, charger, hub, case | 1 | $6,969 | $6,969 | [[22](SOURCES.md#22)] |
| Extra Matrice 4 series batteries | 2 | $245 | $490 | [[47](SOURCES.md#47)] |
| Low-noise propellers (second noise condition for Q1) | 1 | $29 | $29 | [[42](SOURCES.md#42)] |
| Drone liability insurance, $1M, annual | 1 | $750 | $750 | [[48](SOURCES.md#48)] |
| Part 107 knowledge test | 1 | $175 | $175 | [[49](SOURCES.md#49)] |
| FAA registration | 1 | $5 | $5 | [[50](SOURCES.md#50)] |
| Ai-Thinker RD-03D 24 GHz radar | 3 | $6.82 | $20.46 | [[51](SOURCES.md#51)] |
| Seeed XIAO ESP32-S3 | 3 | $7.49 | $22.47 | [[52](SOURCES.md#52)] |
| Seeed MR60BHA2 60 GHz breathing kit | 1 | $24.21 | $24.21 | [[33](SOURCES.md#33)] |
| Seeed Wio Tracker L1 Pro: collar node and base | 2 | $43 | $86 | [[34](SOURCES.md#34)] |
| Heltec WiFi LoRa 32 V3, 902–928 MHz: helper beacon | 1 | $17.90 | $17.90 | [[53](SOURCES.md#53)] |
| Batteries, enclosures, cables, mounts | 1 | $150 | $150 | *(ASSUMPTION)* |
| Echo Meter Touch 2 PRO ultrasonic microphone | 1 | $349 | $349 | [[54](SOURCES.md#54)] |
| AudioMoth v1.2.0 static recorders | 2 | $99.99 | $199.98 | [[55](SOURCES.md#55)] |
| Extech 407780A Type 2 sound level meter | 1 | $1,849 | $1,849 | [[56](SOURCES.md#56)] |
| Extech 407744 acoustic calibrator | 1 | $409 | $409 | [[56](SOURCES.md#56)] |
| Polar H10 heart-rate sensor | 1 | $89.21 | $89.21 | [[57](SOURCES.md#57)] |
| Dog chest strap for the H10 | 1 | $40 | $40 | *(ASSUMPTION)* |
| GoPro HERO13 Black | 1 | $429.99 | $429.99 | [[58](SOURCES.md#58)] |
| GoPro Shorty tripod | 1 | $44.99 | $44.99 | [[58](SOURCES.md#58)] |
| Board-certified veterinary behaviourist: protocol review, then video review | 2 | $665 | $1,330 | [[59](SOURCES.md#59)] |
| Veterinary check before Step 1 | 1 | $150 | $150 | *(ASSUMPTION)* |
| Second video coder, 20 h at $25 | 1 | $500 | $500 | *(ASSUMPTION)* |
| Airfare, round trip (GSA City Pair benchmark, 2 × $249) | 3 | $498 | $1,494 | [[60](SOURCES.md#60)] |
| Lodging, 4 nights per trip at $113 | 3 | $452 | $1,356 | [[61](SOURCES.md#61)] |
| Meals and incidentals, 3 × $68 + 2 × $51 per trip | 3 | $306 | $918 | [[61](SOURCES.md#61)] |
| Car rental, 5 days per trip at $60 | 3 | $300 | $900 | *(ASSUMPTION)* |
| Storage and backup drives | 1 | $150 | $150 | *(ASSUMPTION)* |
| Contingency, 10% of direct costs | $1,895 |  |

### Where the budget can move

1. **Savings:** a university partner lending a calibrated sound level meter removes $2,258. If the study dog lives near the field and the founder relocates for the 12 weeks, travel falls from $4,668.

1. **Prices to re-check at purchase:** three sensor prices and the heart-rate sensor were on sale on the day of reading; the RD-03D showed only 3 units in stock.

1. **Timing risk:** a pending FCC proposal could end new sales of thermal drones such as the Matrice 4T [[28](SOURCES.md#28)], so the airframe is bought in week 1. The Matrice 4 series is not NDAA-compliant [[62](SOURCES.md#62)], which matters for partners, not for this study.

1. **Not included:** a calibrated ultrasonic reference microphone. The listed ultrasonic recorders give relative, not absolute, levels above 20 kHz; absolute calibration is a Phase 2 task with an acoustics lab.

## Roadmap

### Phase 1: 12 weeks, from the date permissions are granted

| Work package | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Permissions: county field, insurance, Part 107, registration |  |  |  |  |  |  |  |  |  |  |  |  |
| Build and bench-test sensor nodes and the shared clock (Q4) |  |  |  |  |  |  |  |  |  |  |  |  |
| Veterinary check; protocol review by a behaviour professional |  |  |  |  |  |  |  |  |  |  |  |  |
| Baseline sessions, no drone (Step 0) |  |  |  |  |  |  |  |  |  |  |  |  |
| Field trip 1: drone noise map (Q1), Steps 1–2 |  |  |  |  |  |  |  |  |  |  |  |  |
| Field trip 2: Steps 3–4 (Q2, Q3) |  |  |  |  |  |  |  |  |  |  |  |  |
| Field trip 3: joint drill and Search Twin v0 (Q5) |  |  |  |  |  |  |  |  |  |  |  |  |
| Video coding, second-coder agreement, analysis |  |  |  |  |  |  |  |  |  |  |  |  |
| Open release of method, code and anonymised data; Phase 2 partner briefings |  |  |  |  |  |  |  |  |  |  |  |  |

Three field trips assume the PI travels from New York for each block of sessions. *(ASSUMPTION: trip count and length set by the session ladder, not yet confirmed against the dog's location and the field's hours)*

### After Phase 1

| Phase | When | Scope | Gate to start |
|---|---|---|---|
| **2. Working-dog cohort** | Months 4–9 | The same protocol on 8–12 SAR and police dogs with Georgia partners; the drone-tolerance profile as a one-page report per dog; Search Twin v1 for live drills | Phase 1 pass marks met; two agency or SAR-team partners signed |
| **3. Paid pilots** | Months 10–18 | Acclimation profiles and Search Twin sold to 3–5 teams; second airframe supported to stay vendor-neutral | Phase 2 shows a decision a handler made differently because of the profile |

## Permissions and compliance checklist

Nothing flies until every row marked "before first flight" is done.

| Item | Requirement | When |
|---|---|---|
| Remote pilot certificate | Part 107 knowledge test, about $175 at a testing centre [[63](SOURCES.md#63)]; recurrent training every 24 calendar months [[64](SOURCES.md#64)] | Before first flight |
| Aircraft registration and Remote ID | $5 per aircraft [[50](SOURCES.md#50)]; the aircraft must meet the Remote ID rule [[65](SOURCES.md#65)] | Before first flight |
| Field access | Written facility-use agreement with Forsyth County Parks & Recreation for Part 107 research flights, since the field is posted as recreational-only [[10](SOURCES.md#10)] | Before first flight |
| Liability insurance | Drone liability cover naming the county as additional insured if the agreement asks for it | Before first flight |
| Airspace | Class G below 400 ft; no LAANC request needed [[12](SOURCES.md#12), [13](SOURCES.md#13)]. Check NOTAMs and temporary flight restrictions on each flight day | Each flight |
| Crowds | Georgia restricts drone flights over mass public gatherings (HB 58, 2025) [[66](SOURCES.md#66)]. Sessions avoid school events and busy field hours | Each flight |
| Dog welfare | Veterinary check; protocol and stop rules reviewed by a behaviour professional; the handler can stop any session at any time and the system never overrides the handler | Before Step 1 |
| Radio | Use only 902–928 MHz LoRa parts. sudo_solder's "Baby Radar" firmware is EU868-only [[35](SOURCES.md#35)], and 869–894 MHz is licensed cellular spectrum in the US [[67](SOURCES.md#67)] | At build |
| Privacy | No bystanders in recorded video; faces blurred before any release | At release |

## Feasibility: conditional go

**Decision.** Should Phase 1 be funded and run as specified: 12 weeks, one dog, a Matrice 4T, the Denmark Park field? **Verdict: CONDITIONAL GO.**

**Conditions.** (1) A written facility-use agreement from Forsyth County Parks & Recreation. (2) Part 107 certificate, registration and insurance in place before the first flight. (3) A behaviour professional signs off the stop rules. (4) The airframe is bought in week 1. (5) No student data without the district's research approval.

| Axis | Rating | Evidence |
|---|---|---|
| Capital | **Strong** | About $21,000 in total, and a third of it is a resaleable airframe. Phase 1 needs no revenue and can be carried by one partner |
| Technology | **Mixed** | Every instrument is off the shelf and priced. Untested: whether low-cost parts hold one clock to 100 ms, and absolute ultrasonic levels (relative only in Phase 1). One dog shows whether the method works, not what dogs do |
| Policy | **Mixed** | Class G airspace with no LAANC request needed. Against: the field is posted recreational-only, an FCC proposal could end new thermal-drone sales, and federal grant rules keep many public partners off DJI aircraft |

**Interactions.** Policy drives capital: the FCC proposal is why the airframe is bought in week 1. Policy shapes the technology: because grant-funded partners cannot fly DJI, the method must be airframe-independent and Phase 2 repeats the noise map on a Blue UAS aircraft.

**Central hypothesis.** Phase 1 is feasible because every instrument exists at a known price, the site is uncontrolled airspace that the county already opens to public-safety drone training, and the one binding constraint, written permission for research flights, can be requested before any money is spent on travel.

**Counterfactual.** Without the study, agencies keep adding drones over their dogs without measurement [[1](SOURCES.md#1)], and acclimation stays anecdotal.

### Top two risks

1. **Dog welfare.** A study that stresses its dog fails on its own terms. Mitigation: published stop rules, professional review before Step 1 and after Step 3, the handler's absolute right to stop, and stops reported alongside results.

1. **Field permission refused.** Mitigation: request it in week 1, before travel is booked; fall back to private land with the owner's written permission in Class G airspace, checked on the FAA airspace map *(ASSUMPTION: no fallback site identified yet)*.

## Open items

| # | Item | How it closes |
|---|---|---|
| 1 | Forsyth County's position on Part 107 research flights at the field; whether Denmark Park has opened | Written request to Parks & Recreation (the county site blocked automated reading) |
| 2 | Where the study dog will be kept during Phase 1, which sets travel cost | PI decision before booking |
| 3 | Whether the Matrice 4T emits near 40 kHz, as two other DJI aircraft do | Q1 measurement, field trip 1 |
| 4 | A final FCC order on previously authorized thermal drones (PS Docket 26-189) | Watch the docket; buy the airframe in week 1 |
| 5 | Named behaviour professional and Georgia SAR handler | Outreach in weeks 1–2 |
| 6 | The working name "Triad" also appears in the NC State literature [[7](SOURCES.md#7)] | Trademark search before any product use |
| 7 | A count of Georgia's registered SAR dog teams [[68](SOURCES.md#68)] | Records request to GEMA (Phase 2) |
