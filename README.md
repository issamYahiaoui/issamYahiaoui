<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/issamYahiaoui/issamYahiaoui/main/assets/banner-dark.svg" />
  <img src="https://raw.githubusercontent.com/issamYahiaoui/issamYahiaoui/main/assets/banner-light.svg" alt="Issam Y. — AI agents, real-time voice, evals." width="100%" />
</picture>

I build production AI agents: real-time voice, retrieval, and the evals and observability that keep them honest. Nine years of shipping full-stack platforms in TypeScript and Python, lately voice agents on LiveKit.

Right now I'm open-sourcing small tools for the parts of an agent stack I kept rebuilding. Each one does one job, ships with its own benchmarks, and works with the others.

### Projects

<!-- PROJECTS:START -->
**Testing and evals**

- 📼 **[Tape](https://github.com/issamYahiaoui/llm-replay-proxy)** · Record real LLM API traffic once, replay it byte for byte in tests, in any language. <sub>Go</sub>
- 👣 **[Trail](https://github.com/issamYahiaoui/agent-trajectory-evals)** · pytest assertions for what an agent did, not just what it said, with the score change posted on every pull request. <sub>Python</sub>
- 📞 **[Caller](https://github.com/issamYahiaoui/voice-agent-evals)** · Regression tests for voice agents with pre-recorded callers, so the same call is placed the same way every time. <sub>Python</sub>
- 🚧 **[Gatekeeper](https://github.com/issamYahiaoui/rag-pr-gate)** · A RAG service where no retrieval change merges without its effect on recall and citation correctness showing up on the pull request. <sub>Python · Next.js</sub>
- 🤺 **[Shootout](https://github.com/issamYahiaoui/agent-harness-shootout)** · The same ten agent tasks run through five harnesses, with trajectories, tokens, latency and success side by side. <sub>Python · Next.js</sub>
- 🎧 **Callsift** · Classify call recordings into a strict QA schema using several engines fused by deterministic rules, with reproducible evals. <sub>TypeScript · Python</sub> _(soon)_

**Agent building blocks**

- 🧰 **[Once](https://github.com/issamYahiaoui/tool-once)** · Define an agent tool once in TypeScript; use it in every SDK and over MCP. <sub>TypeScript</sub>
- 📒 **[Ledger](https://github.com/issamYahiaoui/agent-memory-ledger)** · A memory service for agents where every write records why it happened and every recall shows its score. <sub>NestJS · Next.js</sub>
- ✍️ **[Countersign](https://github.com/issamYahiaoui/agent-tool-confirm)** · Human approval for destructive agent tool calls, as a small library: the model cannot change the arguments between preview and execution. <sub>TypeScript · Python</sub>
- ✂️ **[Tailor](https://github.com/issamYahiaoui/llm-context-fit)** · Fit a conversation into a token budget without breaking it: tool results are cut by whole records, stay valid JSON, and say how much was removed. <sub>Rust</sub>
- ⚖️ **[Verdict](https://github.com/issamYahiaoui/llm-decide)** · Ask a model a typed question and get probabilities, not prose. <sub>Python</sub>
- 🧱 **[Stack](https://github.com/issamYahiaoui/agent-stack)** · All of the above, wired together and running from one compose file. <sub>Compose</sub>

**Performance and observability**

- ⏱️ **[Stopwatch](https://github.com/issamYahiaoui/voice-latency-bench)** · How much latency does your voice agent framework add, and how do Arabic and English compare? <sub>Python · Next.js</sub>
- 🔦 **[Beacon](https://github.com/issamYahiaoui/agent-observability-grafana)** · One Grafana stack for agents on any SDK: telemetry normalised to the OpenTelemetry GenAI conventions, with dashboards on top. <sub>OTel · Grafana</sub>
- 🧹 **[Thrift](https://github.com/issamYahiaoui/prompt-cache-lint)** · Find what breaks your prompt cache, offline, in CI, and put a price on it. <sub>Rust</sub>
- 🚪 **[Open Door](https://github.com/issamYahiaoui/ai-crawl-readiness)** · Can AI crawlers and answer engines actually read your site? One binary, one score, with evidence. <sub>Go</sub>
<!-- PROJECTS:END -->

### Recent releases

<!-- RELEASES:START -->
- [Stack v0.1.3](https://github.com/issamYahiaoui/agent-stack/releases/tag/v0.1.3) · Dec 2, 2026
- [Once v0.1.2](https://github.com/issamYahiaoui/tool-once/releases/tag/v0.1.2) · Dec 2, 2026
- [Gatekeeper v0.1.1](https://github.com/issamYahiaoui/rag-pr-gate/releases/tag/v0.1.1) · Dec 2, 2026
- [Verdict v0.2.0](https://github.com/issamYahiaoui/llm-decide/releases/tag/v0.2.0) · Dec 2, 2026
- [Thrift v0.2.0](https://github.com/issamYahiaoui/prompt-cache-lint/releases/tag/v0.2.0) · Dec 2, 2026
- [Beacon v0.1.2](https://github.com/issamYahiaoui/agent-observability-grafana/releases/tag/v0.1.2) · Dec 2, 2026
<!-- RELEASES:END -->

<samp>TypeScript · Python · Go · Rust · NestJS · FastAPI · Next.js · LiveKit · OpenTelemetry · Cloudflare · AWS</samp>
