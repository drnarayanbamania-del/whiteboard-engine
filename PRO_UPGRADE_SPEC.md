# PRO Upgrade Specification

## Product goal

Build a reusable Whiteboard Quiz Video agent that converts a voice recording into a verified, timed, illustrated whiteboard lesson and its publishing assets.

## End-to-end workflow

1. Accept an audio recording and transcribe it.
2. Produce a timestamped board plan aligned to the narration.
3. Verify quiz questions and answers against authoritative source material.
4. Build visual explanations using supported board visual types.
5. Render the video with narration and synchronized board elements.
6. Run structural, timing, audio, and visual QA.
7. Generate a thumbnail, YouTube SEO pack, and PDF notes.
8. Deliver the video and supporting assets with a clear QA report.

## Visual system

Supported visual types include maps, images, charts, trees, cycles, icons, and numbers. Map visuals must be rendered from bundled geographic data, not generated as map pictures. Generated image assets must contain no text; labels, captions, and callouts are composed as editable overlays.

## Image sourcing modes

- Automatic: automatically source or generate suitable visual assets.
- Upload: use assets supplied by the user.
- Mixed: combine supplied assets with automatically sourced assets.

The selected mode must be explicit in the workflow and reflected in the board plan.

## Compatibility requirements

Preserve the existing board schema, supported page types, and user-facing workflow when implementing the engine. Do not silently remove existing features or change the established UI.

## Production requirements

- Validate board structure before rendering.
- Keep narration timing and visual timing traceable.
- Report missing assets and unsupported visual instructions.
- Provide actionable render and QA errors.
- Keep generated labels separate from image pixels.
- Include setup instructions and reproducible test fixtures.

## Implementation status

This file is a specification. The repository was empty before this documentation initialization; executable transcription, validation, rendering, and publishing modules are not included in this commit. Do not describe the engine as production-ready until those modules and end-to-end tests exist.

## Optional renderer reference

masihsultani/whiteboard-animator may be evaluated as an optional image-animation renderer. It is not a complete agent replacement and does not supply this project's board planning, answer verification, map/chart/tree/cycle visual system, SEO, or PDF workflow. Review its MIT license and retain attribution if any code is incorporated.
