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

Not yet verified end-to-end with a real user recording. The first run requires downloading a Whisper model.

## Phase 2B — Offline text-to-speech
Added:
- Optional Mithi Tiny integration using CPU-only inference.
- Both Satvik (male) and Charvi (female) voices.
- Hindi and 10 additional supported Indic/English languages.
- Board text extraction and UTF-8 narration-file input.
- Separate optional dependency manifest; base renderer requirements and board schema remain backward-compatible.
- WAV outputs can be selected through the existing project-relative `audio` field.
- Unit tests covering board-text extraction and voice configuration.

Validation status:
- The TTS script and tests have been committed, but the test suite and model inference have not been executed in this environment.
- Full model inference requires installing the optional dependencies and downloading Mithi Tiny weights on the user's machine.
- Do not treat the small model-weight size as the total installation size; PyTorch and its dependencies are substantially larger.

## Remaining limitations
- No official answer research or quiz-answer verification.
- No genuine map geometry renderer; map visual is an explicit placeholder.
- No AI image generation provider integration; automatic/mixed image generation is not implemented.
- No thumbnail, SEO pack, or PDF export yet.
- Rendering is slide-based, not handwriting animation.
