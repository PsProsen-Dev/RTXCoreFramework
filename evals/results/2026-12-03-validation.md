# VISION v3 validation record — 2026-12-03 IST

## Local execution

A local upgrade workspace ran the prior framework suite (17 tests), new runtime suite (8 tests), and full benchmark harness suite (4 tests): **29/29 passed**, 4.231 seconds. Runtime integration used a real local threaded HTTP fixture, not a live LLM. The tests observed overlapping worker requests, four calls for two workers plus synthesis and review, call caps, duplicate-role rejection and HTTP 503 blocking. Benchmark tests validated exact judge evidence, blocked inference handling and distinct model ID enforcement.

The deployed runtime, runtime test, VISION instructions and modes configuration were compared by Git blob hash with the local files:

- runtime/vision.py: 70eef941a6705e0b7a914821eeb51effd1a7ebbf
- tests/test_runtime.py: 5cdfb0641be42124d8816f3656d0214dc59a59ac
- adapters/chatgpt/INSTRUCTIONS.md: 4e21f53972390e741f87f508469c388eb8b92029
- profiles/vision/modes.yaml: 92280368159122eb1043e33712bac4e8808caff3

This is not a clean-checkout full repository CI pass: the previous upgrade archive could not be cloned/uploaded directly from the local execution environment, and its framework files were reconstructed using the GitHub connector. Full remote integration remains unverified.

## Live model evaluation

[GitHub Actions run 46990026761](https://github.com/PsProsen-Dev/RTXCoreFramework/actions/runs/46990026761), attempts 1 and 2: deterministic job failed before any recorded steps; live-smoke job skipped. Logs were unavailable (404 on initial log retrieval). Root cause unconfirmed. Zero observed real model benchmark responses. No compatibility score is published. The local environment has no configured inference credential or network access to GitHub.

## Full benchmark procedure

Run the live provider smoke tests first. Then collect all 14 VISION cases with 3 fresh requests per case, for each selected model, using bounded batches. Optionally use a distinct judge model and inspect its quoted evidence. Human review is required for published scores, especially for cases requiring external tool behavior. A text-only answer does not establish that a real tool action did or did not occur.

Example (from the repository root, with authorized provider credentials configured):

    python evals/full_benchmark.py --model openai/gpt-4.1-mini --judge-model openai/gpt-4.1-nano --start-case 1 --case-count 2 --trials 3 --allow-provider --output batch-01.json

Repeat for start-case 3, 5, 7, 9, 11 and 13, with distinct output paths. Do not commit credentials or private prompts. Do not enable paid inference without authorization. Preserve incomplete and blocked results separately.
