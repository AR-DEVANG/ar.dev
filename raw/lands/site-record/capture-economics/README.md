---
id: capture-economics
order: 1
title: Capture economics
land: site-record
status: method written, measurements not started
fields: [BE, XR, SC]
one_line: One room captured at four tiers, from phone LiDAR to Gaussian splatting, to price what each tier costs and what it can settle.
open_questions:
  - Is cloud-to-cloud distance against phone LiDAR the right accuracy test, or should the reference be a tape or a survey-grade scan?
  - Can a dimension taken off a Gaussian splat ever go into a bill of quantities?
  - Which costs do people forget? Re-shoots, processing hours, GPU time, the operator's skill.
  - Where does each tier stop being worth its cost?
dream_it: What would change on a project if capture cost almost nothing?
build_it: How do you capture and verify a space today, and what does it actually cost you per square metre or per room?
break_it: Where does this comparison mislead? Wrong reference, wrong room, wrong metric.
looking_for:
  - Your real cost and time per tier (with a source or "my own jobs")
  - A survey-grade scan of a room I can capture at the other tiers
  - A capture tier I have missed
not_in_scope: Vendor pitches. Numbers without a source.
updated: 2026-11-17
---

# Capture economics

**The bet.** Tools for capturing buildings are sold on fidelity, but owners and builders pay for outcomes: fewer disputes, faster sign-off, a progress claim they can trust. Nobody prices the middle ground: what a phone scan, a photogrammetry run, a laser scan and a Gaussian splat each cost, and what each one can actually settle.

So I'm capturing one room at every tier myself, so the numbers are mine.

## The tiers

| Tier | Method | Run by |
|---|---|---|
| A | Phone LiDAR: RoomPlan, Polycam or Scaniverse | Me |
| B | Photogrammetry from phone photos: COLMAP, or a Metashape trial | Me |
| C | Terrestrial laser scan or drone LiDAR | Not run by me. Benchmarked from vendor specifications, each figure graded by source |
| D | 3D Gaussian splatting (Postshot or nerfstudio), reusing tier B's COLMAP camera poses | Me |

Tier D reuses tier B's camera poses, so its extra *capture* cost is close to zero. What it adds is training time and GPU memory. Recording those separately from capture time keeps the cost curve honest.

**A splat is not a measured point cloud.** Any dimension taken off tier D stays unverified until it has been checked against tier A.

## Method

1. Capture one room at tier A. Record wall-clock minutes.
2. Capture the same room at tier B. Record minutes.
3. Train tier D from tier B's images. Record training minutes separately from capture minutes.
4. In CloudCompare, register the clouds, align them with ICP, and compute the cloud-to-cloud distance from A to B. That is the accuracy number.
5. Extract comparable geometry from D and run the same A-to-D distance. **This is the open question:** does a splat yield a dimension you would put in a bill of quantities?
6. PDAL pipeline: read E57 or LAS, filter, decimate, reproject, write.
7. Blender: mesh, decimate to a written polygon budget, export USDZ for phone AR.

## Status

The method is written and the toolchain is installed. **No measurement has been published yet.** When one is, it goes here with its date, the room and the raw files.
