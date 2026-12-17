**Senior software engineer in the UAE.** I build production AI agents: real-time voice, retrieval, and the evals and observability that keep them honest. Nine years of shipping full-stack platforms in TypeScript and Python, lately voice agents on LiveKit.

Right now I'm open-sourcing small tools for the parts of an agent stack I kept rebuilding. Each one does one job, ships with its own benchmarks, and works with the others.

**[Browse them all and try them in your browser →](https://agent-stack.mr-issam-yahiaoui.workers.dev)**

<a href="https://agent-stack.mr-issam-yahiaoui.workers.dev"><picture>
<source media="(prefers-color-scheme: light)" srcset="assets/index-light.gif">
<img src="assets/index-dark.gif" alt="The index page: a map of how the open-source agent tools connect, grouped into Build, Test, Voice and Run" width="100%">
</picture></a>

### Projects

<!-- PROJECTS:START -->
**Testing and evals**

- 📼 **[Tape](https://github.com/issamYahiaoui/llm-replay-proxy)** `Go` · Record real LLM API traffic once, replay it byte for byte in tests, in any language.
- 👣 **[Trail](https://github.com/issamYahiaoui/agent-trajectory-evals)** `Python` · pytest assertions for what an agent did, not just what it said, with the score change posted on every pull request.
- 📞 **[Caller](https://github.com/issamYahiaoui/voice-agent-evals)** `Python` · Regression tests for voice agents with pre-recorded callers, so the same call is placed the same way every time.
- 🚧 **[Gatekeeper](https://github.com/issamYahiaoui/rag-pr-gate)** `Python · Next.js` · A RAG service where no retrieval change merges without its effect on recall and citation correctness showing up on the pull request.
- 🤺 **[Shootout](https://github.com/issamYahiaoui/agent-harness-shootout)** `Python · Next.js` · The same ten agent tasks run through five harnesses, with trajectories, tokens, latency and success side by side.
- 🎧 **[Callsift](https://github.com/issamYahiaoui/callsift)** `TypeScript · Python` · Classify call recordings into a strict QA schema using several engines fused by deterministic rules, with reproducible evals.

**Agent building blocks**

- 🧰 **[Once](https://github.com/issamYahiaoui/tool-once)** `TypeScript` · Define an agent tool once in TypeScript; use it in every SDK and over MCP.
- 📒 **[Ledger](https://github.com/issamYahiaoui/agent-memory-ledger)** `NestJS · Next.js` · A memory service for agents where every write records why it happened and every recall shows its score.
- ✍️ **[Countersign](https://github.com/issamYahiaoui/agent-tool-confirm)** `TypeScript · Python` · Human approval for destructive agent tool calls, as a small library: the model cannot change the arguments between preview and execution.
- ✂️ **[Tailor](https://github.com/issamYahiaoui/llm-context-fit)** `Rust` · Fit a conversation into a token budget without breaking it: tool results are cut by whole records, stay valid JSON, and say how much was removed.
- ⚖️ **[Verdict](https://github.com/issamYahiaoui/llm-decide)** `Python` · Ask a model a typed question and get probabilities, not prose.
- 🧱 **[Stack](https://github.com/issamYahiaoui/agent-stack)** `Compose` · All of the above, wired together and running from one compose file.

**Performance and observability**

- ⏱️ **[Stopwatch](https://github.com/issamYahiaoui/voice-latency-bench)** `Python · Next.js` · How much latency does your voice agent framework add, and how do Arabic and English compare?
- 🔦 **[Beacon](https://github.com/issamYahiaoui/agent-observability-grafana)** `OTel · Grafana` · One Grafana stack for agents on any SDK: telemetry normalised to the OpenTelemetry GenAI conventions, with dashboards on top.
- 🧹 **[Thrift](https://github.com/issamYahiaoui/prompt-cache-lint)** `Rust` · Find what breaks your prompt cache, offline, in CI, and put a price on it.
- 🚪 **[Open Door](https://github.com/issamYahiaoui/ai-crawl-readiness)** `Go` · Can AI crawlers and answer engines actually read your site? One binary, one score, with evidence.
<!-- PROJECTS:END -->

### Recent releases

<!-- RELEASES:START -->
- [Open Door v0.12.0](https://github.com/issamYahiaoui/ai-crawl-readiness/releases/tag/v0.12.0) · Dec 17, 2026
- [Verdict v0.13.0](https://github.com/issamYahiaoui/llm-decide/releases/tag/v0.13.0) · Dec 17, 2026
- [Thrift v0.11.1](https://github.com/issamYahiaoui/prompt-cache-lint/releases/tag/v0.11.1) · Dec 17, 2026
- [Tailor v0.13.0](https://github.com/issamYahiaoui/llm-context-fit/releases/tag/v0.13.0) · Dec 17, 2026
- [Beacon v0.11.0](https://github.com/issamYahiaoui/agent-observability-grafana/releases/tag/v0.11.0) · Dec 17, 2026
- [Gatekeeper v0.10.1](https://github.com/issamYahiaoui/rag-pr-gate/releases/tag/v0.10.1) · Dec 17, 2026
<!-- RELEASES:END -->

<samp>TypeScript · Python · Go · Rust · NestJS · FastAPI · Next.js · LiveKit · OpenTelemetry · Cloudflare · AWS</samp>
