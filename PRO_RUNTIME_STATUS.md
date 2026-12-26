# Runtime status

## Phase 1 — CPU renderer MVP
Verified locally on 2026-12-26:
- Board validation passed for a four-page Hindi sample.
- FFmpeg rendered an MP4 at 1280x720, 30 fps.
- ffprobe QA passed and confirmed output duration.

## Phase 2A — Timestamped transcription handoff
Added:
- Optional faster-whisper transcription script with CPU/int8 defaults.
- JSON, plain text and SRT timestamp exports.
- Editable board draft generator from transcript segments.
- Separate optional dependency file to keep the base renderer lightweight.
- Project-relative asset/path guidance; board draft does not silently set an external audio path.

Not yet verified end-to-end with a real user recording in this environment. The first run requires downloading a Whisper model.

## Remaining limitations
- No official answer research or quiz-answer verification.
- No genuine map geometry renderer; map visual is an explicit placeholder.
- No AI image generation provider integration; automatic/mixed image generation is not implemented.
- No thumbnail, SEO pack, or PDF export yet.
- Rendering is slide-based, not handwriting animation.
