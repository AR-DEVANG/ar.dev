---
id: building-twin
order: 3
title: The building twin starts with the O&M manual
land: site-record
status: argument, not yet tested with facility managers
fields: [BE, XR, SC]
one_line: A digital twin of a building is built on the operation and maintenance manual, not on the 3D capture; the capture only places it in space.
open_questions:
  - When something breaks, what do facility managers actually open first? The O&M manual, an asset register, or a phone call?
  - Do BOQ lines survive to handover in enough detail to become O&M assets one-for-one?
  - Will owners pay for a walkthrough with no asset data, which would make the capture the first sale after all?
  - Who controls the MEP signals, the owner or the building-management vendor?
dream_it: If the O&M manual were the spine, what would a twin let a building's owner do that nobody can do today?
build_it: You run or maintain buildings. What does your asset list look like, where does it live, and how stale is it?
break_it: Which of the four falsifiers below is already true in your experience?
looking_for:
  - Facility managers and maintenance leads willing to answer three questions
  - Contractors who can show what a BOQ looks like at handover
  - Counter-examples from twins that started with the scan and worked
not_in_scope: Vendor product pitches.
updated: 2026-11-17
---

# The building twin starts with the O&M manual

> **Confidence: low.** This is an argument, not a finding. It hasn't yet been tested with a facility manager, an owner or a contractor. Interviews are the test, and this page is an invitation to that test.

## The claim

A digital twin of a building needs a backbone: one document that lists what the building contains, how each item should behave, and who looks after it. That backbone is the **operation and maintenance (O&M) manual**.

- **The capture is not the twin.** A scan or Gaussian splat supplies geometry and places the backbone in space.
- **The BOQ is the precursor.** It lists the same items as quantities while the building is bought and built. At handover those items become the O&M manual's assets.
- **MEP is where the lifetime value sits.** Mechanical, electrical and plumbing systems change, fail and get paid for every year. Structure and finishes rarely do.

## Why the connection holds

**Each layer has a parallel in other industries.** A published consulting model of an operational twin for a bank starts from the bank's existing register of processes, risks and controls. It connects the other programmes to that register, then adds agents. A building's register is its list of assets, their maintenance tasks and their owners. Both registers already exist on paper, both are usually out of date, and both describe how things should work rather than how they do.

**The BOQ comes before the manual.** A BOQ line (a pump, a fan-coil unit, a distribution board) becomes an O&M asset at handover. Whoever holds the BOQ has the asset list before the building exists.

**MEP is where the triggers are.** An always-on twin needs signals: a pump's run hours, a leak sensor, a chiller's power draw, a service visit. In a building, those come from MEP.

**The capture places the spine in the building.** A splat or scan shows where each asset sits. That answers the facility manager's question "where is that valve, that duct, that cable?" The capture is necessary. It is layer one of the building, but not layer one of the product.

## What would prove this wrong

1. **Facility managers never open the O&M manual.** If they work from a CAFM or CMMS asset register, from memory, or from contractor logs, then the spine is that register.
2. **Buyers pay for the visual first.** If owners or architects pay for a walkthrough with no asset data, the capture is the first sale and this argument has the order wrong. It would still hold for lifetime value.
3. **The BOQ doesn't survive to handover.** If BOQ items are too aggregated to match assets one-for-one ("MEP works, lump sum"), the precursor link breaks, and the spine has to come from submittals instead.
4. **MEP data is locked by vendors.** If the building-management vendor controls the signals, the lifetime value goes to the vendor.
