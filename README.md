# Whiteboard Quiz Video — PRO Edition

**Status: Documentation/specification starter — not yet an executable video engine.**

This repository is being initialized with the PRO workflow and implementation scope. The current PRO package defines the intended agent behavior, board schema guidance, visual types, setup guidance, image sourcing modes, and quality requirements.

## Intended workflow

1. Ingest a voice recording and transcribe it.
2. Create a timestamped whiteboard plan.
3. Verify quiz answers against an authoritative source.
4. Render the whiteboard video and run quality checks.
5. Prepare a thumbnail, YouTube SEO metadata, and PDF notes.

## Image sourcing modes

- **Automatic:** source or generate visuals according to the task.
- **Upload:** use user-provided visual assets.
- **Mixed:** combine uploaded assets with automatically sourced visuals.

Generated images must not contain embedded text; labels and callouts are overlaid separately. Map visuals must use bundled geographic data rather than AI-generated map imagery.

## Scope and limitations

The PRO specification preserves the existing planned page types and workflow. However, this repository was empty when inspected. No executable source code, renderer, transcription scripts, or test suite were present to upgrade. This initial commit therefore establishes documentation only; it does not claim that rendering or end-to-end automation is implemented.

An optional upstream renderer reference is documented in the PRO upgrade notes. It is an image-animation renderer, not a complete replacement for this agent.

## Next implementation milestone

Add and test the executable modules for transcription, board validation, visual generation/sourcing, rendering, QA, thumbnail/SEO generation, and PDF notes. Keep the existing board format and user-facing workflow backward-compatible.

## License

Review and add the appropriate project license before distributing executable code or vendored third-party components.
