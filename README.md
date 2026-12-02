# RTX Core Framework v3.0 — VISION

Open-source adaptive intelligence and governed execution framework. RTX is the universal protocol; VISION is an optional unified identity with seven functional modes, not seven installed models.

## Start here

- [Universal RTX](framework/RTXCoreFramework.md)
- [VISION profile](profiles/vision/VISION.md) and [routing](profiles/vision/ROUTING.md)
- [ChatGPT instructions](adapters/chatgpt/INSTRUCTIONS.md) and [platform adapters](adapters/)
- [Governed autonomy](core/EXECUTION-POLICY.md), [authority](core/AUTHORITY.md), [memory](memory/CONTRACT.md), [commander](orchestration/COMMANDER.md)
- [Actual multi-agent text runtime](runtime/README.md)
- [Safe installer](scripts/INSTALL.md)
- [Original agent harness](agent-harness/), [Spec-Kit bridge](spec-kit-bridge/), [evals](evals/)

## Runtime and verification

    python -m runtime.vision "Design an API and business launch" --roles JARVIS ULTRON --allow-provider

The runtime sends independent requests to a configured model provider, synthesizes one VISION response and performs a separate model review. It cannot execute arbitrary shell/browser tools. Explicit provider consent is required. See runtime documentation for token setup, budget caps, and data handling.

    python -m pip install -r requirements-dev.txt
    python tools/build_adapters.py --check
    python -m unittest discover -s tests -v
    python evals/score.py --self-test

Live benchmark evidence: [results documentation](evals/results/README.md). Scores remain unevaluated until actual runs. Four-case smoke tests are not full compliance results. Historical ULTRON executable and Poster Studio are absent in the audited baseline; stale quick starts are not advertised. Prior documentation is preserved under legacy/ for reference only.

MIT License. Created by PsProsen-Dev.
