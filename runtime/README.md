# VISION multi-agent runtime

Run actual independent specialist inference calls concurrently, then a commander synthesis and a separate review inference. Python 3.10+; no dependencies for the runtime. Read-only text collaboration, not a shell or browser agent. A model review is not proof of an external action. The final state stays pending_verification until actual acceptance evidence is checked.

    python -m runtime.vision "Design a software API and business strategy" --roles JARVIS ULTRON --allow-provider

Set VISION_API_TOKEN (or GITHUB_TOKEN for GitHub Models) in the local environment, not source control. VISION_ENDPOINT can point to an OpenAI-compatible endpoint; use a model ID supported there. For local Ollama use its loopback OpenAI-compatible endpoint and local model ID. Never submit private client data without authorization. Maximum three concurrent workers, ten calls per run, no automatic retries, bounded output and request timeout. Each response records model, request ID, usage and latency when returned. Local JSON report creation is optional and refuses overwrite. Cost is provider-dependent; do not enable paid inference without approval. The deterministic router is a baseline, not semantic routing. All roles share the selected model in this implementation.
