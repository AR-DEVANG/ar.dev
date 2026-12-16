---
id: room-scan
order: 4
title: Room scan pipeline
land: site-record
status: workflow written, first end-to-end run pending
fields: [BE, XR]
one_line: A capture-to-model pipeline from a phone video to a Gaussian splat, a measured check and a point cloud an architect can open in BIM.
open_questions:
  - Where does a first-time user get stuck? That list is the real output of the first run.
  - Is the splat-to-point-cloud route (CloudCompare, then E57, then ReCap) the shortest way into Revit, or is there a better path?
  - Is three tape-against-viewer measurements enough of a check before handing the model to anyone?
dream_it: If this ran in one click on a phone, who would use it and for what?
build_it: Which stage would you swap for a better tool, and why?
break_it: Which stage silently corrupts scale or geometry?
looking_for:
  - People who have taken splats into Revit, Archicad or Rhino
  - A better measurement check than three tape readings
  - Reports of where you got stuck running a pipeline like this
not_in_scope: Paid-tool sales pitches.
updated: 2026-11-17
---

# Room scan pipeline

A plain workflow for turning a phone capture of a room into something an architect can work with. The first run is a test: its real output is the list of places where a first-time user gets stuck.

## Stages

| # | Stage | Tool | Output |
|---|---|---|---|
| 1 | Capture | Phone, a handheld gimbal, or a 360 camera | `.mov` / `.mp4` |
| 2 | Look before ingest | Frames from the start, middle and end match the room | a yes in the session log |
| 3 | Frames | ffmpeg | `frames/` |
| 4 | Camera poses | COLMAP (a CUDA build on Windows; the arm64 build on a Mac is slower) | `sparse/0/` |
| 5 | Train the splat | Postshot or nerfstudio splatfacto on an NVIDIA GPU; Brush or OpenSplat on a Mac | `.ply` |
| 6 | Clean and view | SuperSplat, in the browser | cleaned `.ply` |
| 7 | Measure | SuperSplat; optionally CloudCompare against a LiDAR scan | three tape-against-viewer readings |
| 8 | To architecture | Splat `.ply` → CloudCompare → E57 → ReCap → `.rcp`, linked in Revit | a BIM model with the room as a point cloud |
| 9 | Present | Unreal Engine 5 with a splat plugin | a navigable scene |
| 10 | Log | Minutes per stage | the cost row for [capture economics](../capture-economics/) |

## Notes

- **Revit links point clouds natively.** It takes indexed RCP/RCS files, and ReCap converts scan data into that format. CloudCompare handles the step before, with E57 and LAS export.
- **Education licences are for learning, not paid work.** The first paid scan or client deliverable needs a commercial seat.
- **A cross-platform alternative is Rhino 8,** which runs natively on Windows and Apple Silicon and handles point clouds.
- **A splat is a radiance field, not a survey.** Stage 7 exists so that no dimension leaves this pipeline unchecked.
