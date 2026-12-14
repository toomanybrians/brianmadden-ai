---
title: Get transcripts in seconds with the new Amazon Transcribe synchronous API
source: AWS Machine Learning Blog
source_id: aws-ml-blog
source_url: https://aws.amazon.com/blogs/machine-learning/get-transcripts-in-seconds-with-the-new-amazon-transcribe-synchronous-api/
author: Mallik Panchumarthy
date_published: '2026-12-08'
date_captured: '2026-12-09'
ingest_method: feed
model: claude-sonnet-5
---

# Get transcripts in seconds with the new Amazon Transcribe synchronous API

## Insights

- AWS launched a third Amazon Transcribe API mode (TranscribeAudio, Nov 20, 2026) that returns a full transcript synchronously in one request/response, filling the gap between batch (job-based, polling) and streaming (persistent connection, live partial results).
- Positioned for interactive use cases where the full audio already exists but the user is waiting: voicemail, recorded support calls, voice notes, agent-assist call segments, and turn-based voice assistants (as opposed to live barge-in scenarios, which still require streaming).
- Supports most existing Transcribe features in a single call: word-level timestamps, smart formatting, language ID/selection, speaker diarization (2–30 speakers), channel identification, custom vocabulary, vocabulary filtering, and PII redaction (6 languages) — no separate setup step needed since vocab/filters can be passed inline.
- Hard limits: audio up to 1 hour, 25MB inline or 500MB via S3, 11 supported languages, available in 13 AWS regions; longer or bulk audio still routes to batch transcription.
- Pricing is $0.0070/minute billed per second; by default AWS can use processed audio to improve the service unless an org opts out via policy.
- Framed explicitly as a migration path for existing batch users with short audio (e.g., under 15 min) who want faster turnaround, with most job settings carrying over as request parameters.
