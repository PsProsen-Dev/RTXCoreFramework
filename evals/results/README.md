# Evaluation evidence

- [2026-12-03 validation and blocker record](2026-12-03-validation.md)
- Smoke runner: ../live_benchmark.py (four exact-match cases per model and concurrent runtime smoke).
- Full VISION runner: ../full_benchmark.py (14 cases, fresh requests, bounded batches, optional distinct-model judging, human-reviewed evidence).

Live smoke output is uploaded by CI as a JSON artifact and printed in its job log. Never count blocked API calls as behavioral passes or failures. No full compliance score until the required trials and transcripts are reviewed. The original 20-case suite targets the legacy RTX profile and is not interchangeable with the VISION suite. Text-only benchmarks do not prove actual external tool execution.
