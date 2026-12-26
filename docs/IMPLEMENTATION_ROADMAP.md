# Implementation Roadmap

This roadmap is the next engineering work after the documentation-only PRO starter.

## Phase 1 — Core contracts
- Establish and version the board JSON/schema.
- Add fixtures for every supported page and visual type.
- Add schema validation and useful error messages.

## Phase 2 — Media pipeline
- Implement audio transcription and timestamp normalization.
- Implement image sourcing modes: Automatic, Upload, Mixed.
- Implement visual asset manifest and missing-asset checks.
- Implement map rendering from bundled geographic data.

## Phase 3 — Rendering
- Implement narration-aware scene timing.
- Render board elements and editable text overlays.
- Evaluate an optional image-animation renderer behind an adapter interface.
- Preserve existing page types and output compatibility.

## Phase 4 — Quality assurance
- Validate audio/video duration and synchronization.
- Check visual overflow, missing assets, unreadable text, and blank scenes.
- Produce a machine-readable and human-readable QA report.

## Phase 5 — Publishing outputs
- Generate thumbnail and YouTube title/description/tags.
- Generate PDF notes from the verified board plan.
- Package outputs and provide a reproducible run summary.

## Release gate
Do not label the engine production-ready until a clean setup, automated tests, and an end-to-end sample render pass on a documented environment.
