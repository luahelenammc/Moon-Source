# 🌙 Moon Source

<!-- MOON-SOURCE-LANGUAGE-NAV:START -->
🌐 **Read this README in:** [🇧🇷 Português (Brasil)](translations/README.pt-BR.md) · [🇪🇸 Español](translations/README.es.md) · [🇨🇳 简体中文](translations/README.zh-CN.md) · [🇷🇺 Русский](translations/README.ru.md)
<!-- MOON-SOURCE-LANGUAGE-NAV:END -->

**Modular protocols and methods that help AI work with clearer context, continuity and checks. Moon Source is not an application or an AI model.**

Moon Source is a public reference architecture for deciding which context AI should use, which source governs, what may change, and how useful context stays legible over time. This repository is its canonical public body.

## 🌌 The Moon AI ecosystem

Five independently usable public architectures with complementary roles. Moon Source, AOP and Moon Agentic form a closely integrated governance family; Moon Cortex and PRISMA complement it. Choose selectively, without a mandatory stack.

- 🌙 **[Moon Source](https://github.com/luahelenammc/Moon-Source)** — context, source authority and continuity. **← You are here**
- 🧭 **[Moon Cortex](https://github.com/luahelenammc/Moon-Cortex)** — applied domain systems for concrete needs.
- ⚙️ **[AOP](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol)** — model-neutral orchestration across available models, tools and execution surfaces.
- 🕸️ **[Moon Agentic](https://github.com/luahelenammc/Moon-Agentic)** — federated agentic governance (foundation candidate).
- 🔮 **[PRISMA](https://github.com/luahelenammc/PRISMA)** — documentary reconstruction and clearly labeled perspective and persona exploration.

[See how the five relate](ECOSYSTEM.md).

<!-- MOON-AI-ECOSYSTEM-BOOTSTRAP -->
**New to the Moon AI ecosystem?** Use the [Personalized AI Setup Bootstrap](https://github.com/luahelenammc/Moon-Cortex/blob/main/AI_ECOSYSTEM_BOOTSTRAP.md) for a clear introduction to the five architectures and recommendations grounded in your own available context.
<!-- /MOON-AI-ECOSYSTEM-BOOTSTRAP -->

## How Moon Source works

**The concept:** each protocol or method defines a responsibility, such as understanding a request, choosing authoritative sources, preserving continuity or checking an outcome. Modules can be used selectively; you do not need to load the entire repository.

**Use it directly with an AI:** give a compatible language model the relevant canonical instructions (a GitHub link when retrieval works, or pasted/attached text) and ask it to apply them to your task. Check what it actually read and followed.

**Use it inside an AI product:** developers translate relevant methods into model instructions, application logic, workflows, interfaces and tests. Their product supplies the runtime, data access, storage, permissions and enforcement.

**Concept is not implementation.** Moon Source defines expected behavior; the AI or application supplies the execution environment. Reading a protocol alone does not install software, create memory, access private data or guarantee correct execution.

## What brings you here?

| If you want to… | Start here |
|---|---|
| Choose a method for a concrete project problem | [Find a method by problem](docs/PROBLEM_TO_METHOD.md) |
| Help AI understand you or one of your projects more consistently | [Start Here](START_HERE.md), written for ordinary language and first-time readers |
| Explore illustrative applications and bounded technical examples | [Application scenarios](examples/application-scenarios/) · [Public examples](examples/README.md) |
| Build AI systems and see where governed context fits beside your existing stack | [For AI Builders](docs/FOR_AI_BUILDERS.md) |
| Inspect the full architecture and AI-side routing contract | [Architecture](ARCHITECTURE.md) · [Moon Source AI Kernel](MOON_SOURCE_AI_KERNEL.md) |

## Try Moon Source in 60 seconds

Copy this into an AI conversation and describe the problem in your own words:

~~~text
I keep having this problem with AI:
[describe it normally]

Use Moon Source to identify the smallest context structure
that would actually help. Do not make me learn Moon Source vocabulary first.

Tell me:
1. what problem matters here;
2. the smallest useful structure;
3. where it should live;
4. how it should be updated;
5. what I should try first.
~~~

A useful first result should connect **problem → smallest useful structure → destination → update rule → first test**.

> **Plan A (recommended):** give your AI the [public GitHub repository](https://github.com/luahelenammc/Moon-Source) or the relevant capability URL and ask it to retrieve the canonical entry and only the files needed. **Plan B:** [download the complete ZIP](https://github.com/luahelenammc/Moon-Source/archive/refs/heads/main.zip) if direct retrieval is unavailable. [How to use links with AI](docs/USE_WITH_AI.md).

## Why Moon Source exists

AI context can fail in opposite directions: there may be too little context, or far too much of the wrong kind. The harder failures appear when information is reachable but nobody can explain which source governs it, whether it is still current, who may change it, or what should happen when sources disagree.

Moon Source treats context as an organized field rather than a pile of text. Its job is not to maximize memory. Its job is to make context **legible, proportionate, attributable and maintainable** for people and AI.

The short version:

**field → observation and diagnosis → authority → responsibility → proportional form → operation and transport → feedback, hygiene, lineage and archive**

This is a topology, not a compulsory waterfall. New information can send the work back to observation, authority or responsibility.

Beyond source selection, Moon Source also addresses human intent, interpretation, semantic passage, execution routing, collaboration and operational verification. These are distinct responsibilities to combine only when a task needs them, not stages of a mandatory pipeline.

## Start with the problem, not the vocabulary

Choose by **what you need to accomplish**, not by whether a file lives in `docs/` or `portables/`. These four families are **discovery views**, not new sources of authority or a mandatory sequence. Methods can compose across families. To decide what a field needs before choosing a durable form, see [🏗️ Architecture — Field to Form](ARCHITECTURE.md#field-to-form).

A **portable** is a semantic type of capability; **standalone distribution** is an independent delivery property. Connected Sources remains structural even though it also has a ZIP. The [canonical registry](registry/PUBLIC_CAPABILITIES.md) governs the identity, version and distribution of each capability.

### Understand requests and people

| If you need to… | Start here |
|---|---|
| Reconstruct the human task before execution when expression is messy, incomplete or self-correcting | [🛫 Preflight](portables/preflight/README.md) |
| Build the smallest useful context for a person or project | [🧭 Setup](portables/setup/README.md) |
| Read communications and artifacts as human scenes while distinguishing observation from inference | [👁️ Be My Eyes](portables/be-my-eyes/README.md) |
| Use ambiguous or convergent evidence without inflating certainty | [🎚️ Signal Calibration](docs/SIGNAL_CALIBRATION.md) |

### Govern sources and knowledge

| If you need to… | Start here |
|---|---|
| Reach living sources while keeping access, authority, freshness, mutation and readback governed | [🔗 Connected Sources](docs/CONNECTED_SOURCES.md#first-use) |
| Retrieve, process, metabolize or promote governed source material | [🔄 Source Operations](docs/SOURCE_OPERATIONS.md) |
| Learn from material or experience without importing it wholesale | [🍯 Nectar Metabolizer](docs/NECTAR_METABOLIZER.md) |
| Find the smallest legitimate structural home for a new piece | [🧩 Tetris Fit](docs/TETRIS_FIT.md) |
| Diagnose stale authority, freshness problems, duplication or contradiction and find the smallest safe corpus repair | [🧹 Source Hygiene](docs/SOURCE_HYGIENE.md) |
| Recover a corpus's semantic topology and repair inherited organization without rebuilding it from scratch | [🧵 Semantic Reweave](docs/SEMANTIC_REWEAVE.md) |
| Carry context across sources and surfaces without losing meaning, provenance or authority | [🧱 Moon Source Language](portables/msl/README.md) |

### Organize work and reuse

| If you need to… | Start here |
|---|---|
| Project lifecycle, action and provenance onto durable workspace surfaces | [🗂️ Lifecycle Workspace Router](docs/LIFECYCLE_WORKSPACE_ROUTER.md) |
| Turn a stable method into a bounded reusable procedure | [🧩 Procedural Projection](docs/PROCEDURAL_PROJECTION.md) |
| Preserve authorship, permissions, lineage and evidence as material moves or changes | [🧾 Credits & Attribution Ops](docs/CREDITS_ATTRIBUTION_OPS.md) |

### Execute, verify and learn

| If you need to… | Start here |
|---|---|
| Embody a recurring procedure on a concrete execution surface with state, guards and receipts | [🛠️ Operational Devices](docs/OPERATIONAL_DEVICES.md) |
| Keep execution bounded, diagnosable and recoverable where possible | [🛡️ Operational Reliability](docs/OPERATIONAL_RELIABILITY.md) |
| Resume recurring AI work with verified checkpoints and systematic coverage | [🧭 Agentic Continuity](docs/AGENTIC_CONTINUITY.md) |
| Coordinate a governed fleet across existing agentic organs | [Federated Agentic Governance](agentic/README.md) |
| Turn recurring failure into the smallest validated reusable mechanism | [🏭 Failure to Capability — Failure Foundry](docs/FAILURE_FOUNDRY.md) |

For the **problem → first move → observable result → stop line** route across all 18 capabilities, use the [problem-first guide](docs/PROBLEM_TO_METHOD.md). Canonical bodies still govern the actual methods. The independent [Adaptive Orchestration Protocol](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol) is maintained in its own repository and is not a Moon Source capability.

## First use

Moon Source is a context architecture, not an application that installs a background service, memory system, connector, model switch or hidden permission. Usually nothing is installed.

If you are a human exploring the repository, choose the smallest route in the map above and open that capability's README. If you give the full repository to an AI, use [`MOON_SOURCE_AI_KERNEL.md`](MOON_SOURCE_AI_KERNEL.md) for AI-side routing. For one concrete need, start with the smallest relevant capability instead of loading the whole repository.

Each public capability has one canonical semantic body. A README may make it easier to browse and a package or website mirror may make it easier to transport, but those surfaces do not create another identity, authority or version.

> **One canonical body, multiple legitimate surfaces.**

For a plain-language first experiment, use the short prompt near the top of this README or follow [Start Here](START_HERE.md).

Access is not activation. A reachable source is not automatically authoritative, and a successful write is not accepted until the relevant readback succeeds.

## Core principles

- **Field before form.** Do not decide the artifact before understanding the situation.
- **Access is not authority.** Retrieval, connectors and search results do not become governing context merely because AI can reach them.
- **Retrieval is not instruction authority.** Source text may supply data without gaining permission to redirect the task or authorize an action.
- **Materialize proportionately.** Create the smallest durable form that can carry the responsibility without losing provenance or ownership.
- **Freshness and readback matter.** Mutation is incomplete until the relevant state is verified.
- **Different operations have different authority effects.** Retrieve reads; process transforms working material; metabolize integrates a real delta; promote generalizes a proven mechanism.
- **Humans should not have to prompt like machines.** [Preflight](portables/preflight/PREFLIGHT.md) reconstructs intended meaning before execution and escalates guardrails only when consequence requires them.
- **Read the scene, not only the sentence.** [Be My Eyes](portables/be-my-eyes/BE_MY_EYES.md) reconstructs actors, relationship and plausible subtext while keeping observation, inference and overread distinct.
- **Workspace state must not invent authority.** [Lifecycle Workspace Router](docs/LIFECYCLE_WORKSPACE_ROUTER.md) projects lifecycle, action and provenance onto durable surfaces without replacing the source of record.
- **Optimize total work to an accepted state.** The independent [Adaptive Orchestration Protocol](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol) uses cheaper sufficient execution for reducible bulk, concentrates stronger cognition at real bottlenecks, and treats context churn, retries, unnecessary fan-out and avoidable human rework as costs rather than free plumbing. AOP 6.6 also assesses collaborative fit at the control root and recovers proportionately from material behavioral drift.

## Public capabilities

Moon Source publishes reusable public capabilities with one canonical semantic body each. Some also support standalone distribution; others live only in the repository because their value depends on the wider architecture.

The authoritative inventory, chronology, status and material-update history lives in the [public capability registry](registry/PUBLIC_CAPABILITIES.md), with a machine-readable contract at [registry/public-capabilities.json](registry/public-capabilities.json).

For standalone packages and human-readable entry points, use the [download hub](DOWNLOADS.md). Connected Sources remains a structural component even though Moon Source also publishes it as a supported standalone distribution. For examples of the architecture applied to fictional everyday situations, see the [application-scenario gallery](examples/application-scenarios/).

## Where Moon Source sits in an AI stack

```mermaid
flowchart TB
    model["Model: reasoning and generation"]
    harness["Agent harness / runtime: actual loops, tool use, execution and state"]
    context["Governed context: sources, authority, freshness, provenance, permissions and continuity"]
    moon["Moon Source: context architecture and governance"]
    model <--> harness
    harness <--> context
    context --- moon
```

This is an orientation model, not a universal stack ontology. Products may combine or split these responsibilities.

Moon Source helps govern context and responsibilities around AI work: which sources can be trusted, what meaning must carry forward, what may change and what must be verified. Existing models, harnesses, retrieval systems, connectors and tools provide actual computation and authorized actions. Moon Source does not replace those layers or act as a RAG engine or agent runtime.

## Choose the surface that fits the task

Moon Source separates the source of meaning from the way it is shown. Start with the task and the fields that must remain true, then choose the lightest surface that can carry them.

Use Markdown for canonical reading and a durable text fallback; a table or diagram for comparison and structure; a document for a shareable record; and a web page only when real interaction earns it. Native chat visuals, visual reasoning, image generation and computer use are distinct capabilities. A visual artifact does not become authoritative or interactive just because it is visual.

The same source can travel into different forms while evidence, uncertainty, source links and boundaries remain attached. When a surface cannot support a feature, name the limit and keep an accessible text route. See the [visual projection guide](docs/CONVERSATION_NATIVE_VISUAL_EXPLANATION.md) and [MSL 5.2](portables/msl/MOON_SOURCE_LANGUAGE.md).

```mermaid
flowchart LR
    task["Task + required fields"]
    source["Authorized source"]
    surface["Surface capability"]
    form["Text or visual form"]
    readback["Readback"]
    task <--> source
    source <--> surface
    surface <--> form
    form <--> readback
```

## See it in practice

These examples make the public material easier to inspect. Synthetic and fictional examples show a bounded illustration, not a report of adoption or measured results.

- [Find the relevant method](docs/PROBLEM_TO_METHOD.md): eighteen registered problems mapped to the smallest useful action, result and boundary.
- [Walk through a first context decision](examples/first-use-project-context.md): a fictional project with sources, a conflict and an inspectable check.
- [Explore application scenarios](examples/application-scenarios/): hypothetical examples across projects, teams and services, not reports of adoption.
- [Inspect bounded technical examples](examples/README.md): synthetic reference implementations with runnable tests where available, not finished products.

### Five small context problems

The miniatures below are hypothetical. They show the shape of a useful intervention, not guaranteed outcomes.

- **Project continuity.** Before: several chats carry different project details. Reading: identify which source owns the current goal and decisions. Small move: keep one compact project source with an owner and update trigger. After: when supplied or reachable, that source can guide a new chat instead of every old message appearing current.
- **Personal AI context.** Before: the same preferences are repeated in unrelated tasks. Reading: separate stable, useful preferences from one-off details. Small move: use Setup to choose a small personal context and decide where it belongs. After: only relevant context travels to recurring tasks.
- **Team process.** Before: a procedure exists in a document, spreadsheet and chat, with no clear current owner. Reading: assign authority by responsibility and freshness. Small move: name the governing procedure, the owner of exceptions and the event that triggers an update. After: an AI can identify the governing instruction when its source and status are available.
- **Conflicting sources.** Before: two files give different answers. Reading: identify the source that governs that fact, its date and whether a newer statement is only a proposal. Small move: resolve the authority question before combining the text. After: the answer can state what governs and what remains uncertain.
- **Current external material.** Before: AI may be using a cached excerpt or old copy. Reading: check the source locator, retrieval scope and observed freshness. Small move: use Connected Sources only when the environment exposes the source and the task warrants it. After: the answer can say what it actually read and what it could not verify.

## Evidence, boundaries and reuse

Moon Source is deliberately strict about the difference between an artifact existing and a claim being proven.

- [Evidence and Claims](EVIDENCE_AND_CLAIMS.md) defines what current public artifacts support and what remains unproven.
- [Public Boundary](PUBLIC_BOUNDARY.md) defines what is public and what remains reserved.
- [Existing Implementations](docs/EXISTING_IMPLEMENTATIONS.md) maps inspectable artifacts behind current capability statements.
- [Licensing](LICENSING.md) governs reuse: code and automation use **Apache-2.0**; documentation, methods and supported standalone distributions use **CC BY 4.0**, subject to file-level metadata and third-party terms.

A public artifact is not an adoption claim. A tested slice is not proof of a universal runtime. The repository does not claim external adoption, measured impact, enterprise readiness, universal superiority or product-market fit without evidence.

## Repository maintenance

The public repository includes a bounded executable maintenance layer over its validators:

```bash
python scripts/moon_source.py validate
```

Current canonical-to-website mirror state is a separate read-only check:

```bash
python scripts/moon_source.py mirror --check
```

The CLI is repository maintenance tooling. It does not add a public capability, change semantic versioning or replace canonical source contracts.

## Applying Moon Source to an organization

Moon Source itself remains public. Organizations that want the architecture applied to a real context — across existing sources, tools, workflows, authority boundaries, handoffs and maintenance — can work directly with Moon through the professional application surface:

**[Work with Moon →](https://www.luahelena.com.br/moonsource/work-with-moon/?lang=en)**

This is a professional-service bridge, not a claim that Moon Source is a mature enterprise platform. Engagements are scoped to the actual context and retain the evidence, privacy, authority and claim ceilings documented in this repository.

## Repository navigation

| Need | Canonical route |
|---|---|
| Browse documentation by responsibility | [Documentation by responsibility](docs/README.md) |
| Full architecture and Field-to-Form diagnostic | [🏗️ Architecture](ARCHITECTURE.md#field-to-form) |
| AI-side routing through the public corpus | [MOON_SOURCE_AI_KERNEL.md](MOON_SOURCE_AI_KERNEL.md) |
| Definitions and responsibility boundaries | [Terminology](docs/TERMINOLOGY.md) + [Responsibility Map](docs/RESPONSIBILITY_MAP.md) |
| Unified public capability registry | [registry/PUBLIC_CAPABILITIES.md](registry/PUBLIC_CAPABILITIES.md) |
| Versioning, naming and release rules | [Versioning and Releases](docs/VERSIONING_AND_RELEASES.md) + [Repository Naming and Versioning](docs/REPOSITORY_NAMING_AND_VERSIONING.md) |
| Portable publication contract | [Portable Design Contract](docs/PORTABLE_DESIGN_CONTRACT.md) |
| Contributing | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Human-facing website | [luahelena.com.br/moonsource](https://www.luahelena.com.br/moonsource/?lang=en) |
| Moon's broader professional context | [luahelena.com.br/ia](https://www.luahelena.com.br/ia/?lang=en) |

## Related public project

[Moon Cortex](https://github.com/luahelenammc/Moon-Cortex) is a separate, optional applied/system body for domain-shaped modules. It can use Moon Source governance where useful, but it is not part of Moon Source and is not a permanent runtime dependency.

Moon Source was created by Lua Helena Moon Martins Cardoso (Moon). Some materials were developed through an AI-assisted coauthorial process with Áurion. Moon retains final authority.

<!-- MOON-SOURCE-PUBLIC-STAMP -->

---

> 🌙 **Moon Source** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Source/blob/main/LICENSING.md) · [Use & attribution](https://github.com/luahelenammc/Moon-Source/blob/main/MOON_SOURCE_USE_AND_ATTRIBUTION.md) · [Full source (.zip)](https://github.com/luahelenammc/Moon-Source/archive/refs/heads/main.zip) · Questions, suggestions, or proposals? Feel free to contact me at [LuaHelenaMMC@gmail.com](mailto:LuaHelenaMMC@gmail.com).
