---
id: room-scan
title: Room scan pipeline
goal: A
order: 4
fields: [BE, XR]
status: workflow written, first end-to-end run pending
one_line: A capture-to-model pipeline from a phone video to a Gaussian splat, a measured check and a point cloud an architect can open in BIM.
updated: 2026-11-17
raw: raw/lands/site-record/room-scan/README.md
---

# Room scan pipeline

A capture-to-model pipeline from a phone video to a Gaussian splat, a measured check and a point cloud an architect can open in BIM.

A plain workflow for turning a phone capture of a room into something an architect can work with. The first run is a test: its real output is the list of places where a first-time user gets stuck.

**State:** workflow written, first end-to-end run pending.

## Open questions

- Where does a first-time user get stuck? That list is the real output of the first run.
- Is the splat-to-point-cloud route (CloudCompare, then E57, then ReCap) the shortest way into Revit, or is there a better path?
- Is three tape-against-viewer measurements enough of a check before handing the model to anyone?

## Looking for

- People who have taken splats into Revit, Archicad or Rhino
- A better measurement check than three tape readings
- Reports of where you got stuck running a pipeline like this

## Not in scope

Paid-tool sales pitches.

## Give feedback

- Dream it: If this ran in one click on a phone, who would use it and for what?
- Build it: Which stage would you swap for a better tool, and why?
- Break it: Which stage silently corrupts scale or geometry?

Full record: [lands/site-record/room-scan/README.md](../../raw/lands/site-record/room-scan/README.md)
