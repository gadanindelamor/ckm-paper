# Report — HOWTHESTORYGOES.md

**BE Framework · gadanin.delamor · 2024**

---

## 1. Nature of the document

This is not technical documentation or a README. It is an **unfinished philosophical-architectural manifesto** — part academic paper, part system design, part personal reflection. It has empty sections (`## Results`, `## Debate`), truncated references, and partially repeats itself toward the end. It was not written to be published: it was written to think.

It is dedicated to Da Vinci and opens with his quote:

> *"Tristo è quel discepolo che non avanza il suo maestro."*
> Sad is the disciple who does not surpass his master.

That quote is not decorative. It defines the system's aspiration: each generation of devices must surpass the previous one.

---

## 2. The core idea

The document proposes a model where AI devices **do not learn alone but collectively** — by "devicekind". Knowledge does not reside in any individual device but in a collective unconscious called **COCO** (Collective COnsciousness), a shared registry where each device publishes its real capabilities.

The only law of the system is:

> **MENTIRIIS.MORIERIS — you lie, you die**

A device cannot publish events it cannot generate or functions it cannot execute. If it does, it violates the system's sole trust contract. The law cannot be forced into compliance — it operates as a selection principle: devices that lie become useless and disappear.

Functions are classified into three types:
- **OBS** — Observation: retrieve information from the environment (see, listen, measure)
- **ACT** — Action: impact the environment without returning data (move, speak, draw)
- **MIND** — Mind: process data without touching the environment (calculate, deduce, imagine)

And it poses a paradox the code has not yet resolved:

> *"Everything that exists in an environment could be a device."*

If the environment itself is a set of devices, the classical agent/environment distinction collapses. The Peace Prayer game, under this logic, should also be a device that publishes its own functions and events to the same registry as all others.

---

## 3. Temporal context: written in 2024

This fact is central to reading the document correctly.

| Milestone | Date |
|---|---|
| HOWTHESTORYGOES.md | 2024 |
| MCP — Anthropic Model Context Protocol | November 2024 |
| A2A Protocol — Google | April 2025 |

The document is not a response to the state of the art, nor a following of trends. It is an **independent and concurrent development** alongside the solutions the industry was converging on in parallel.

**COCO** — the collective registry of device capabilities — is structurally the same problem MCP came to solve: a standard protocol for tools and agents to publish their capabilities to an orchestrator. They arrived at the same place by different routes.

**The JSON-NC Request Call Protocol** described in the document is a variant of JSON-RPC — exactly the technical foundation MCP uses internally. The convergence is not coincidence: both were attacking the same real problem.

**The M.M rule** names — before the industry did — one of the most concrete problems in multi-agent systems: agents declaring capabilities they do not have (tool hallucination, unreliable tool calling). The industry calls it a reliability problem. The document calls it a governance law and assigns it a consequence: death.

---

## 4. State of the implementation

| Concept from the document | Status in code |
|---|---|
| Devices with OBS / ACT / MIND functions | Implemented — `Device` + `metalang.py` |
| Publish / bind / execute functions and events | Implemented — `EventCallbackHandler`, `FunctionCallHandler` |
| M.M rule | Implicit — no programmatic enforcement |
| Device procreation | Exists in `dyncode/procreator.py` — manual, not algorithmic |
| COCO — persistent collective registry | **Not implemented** |
| Devices that learn and improve across generations | **Not implemented** |
| Device death upon goal completion | **Not implemented** |
| Environment as device | Philosophically proposed, unresolved |
| Distributed Request Call Protocol between devices | No — code calls external APIs (OpenAI, ElevenLabs), no P2P between devices |

The current `EventCallbackHandler` is COCO's embryo: an in-memory, local, stateless event bus with no capacity to reason about registered capabilities. It is the right starting point, but a real COCO would require a queryable knowledge graph where the system can reason about which device to select for which task.

Today that role is played by default by GPT-4o: it receives observations, consults the available functions, decides. It is a valid implementation but centralized, dependent on an external API, and with no memory between sessions. It is provisional COCO.

---

## 5. What the document does not say but the code reveals

The implementation has shortcuts the document would not authorize: `organization` and `project` hardcoded in the OpenAI handler, mocked functions instead of those dynamically published by the context, the Peace Prayer game treated as environment rather than device. These are pragmatic compromises of exploration — normal and necessary — but they create a gap that grows over time.

The document is also unfinished at its most important moment: the `## Results` and `## Debate` sections are empty. Precisely where the confrontation between vision and real experiment should appear (did it work? what did the system learn?) there is nothing. That can mean two things: the experiment was interrupted, or the answers are still open.

---

## 6. Objective assessment

The `be/` framework is not a project following trends. It is the testbed for an architecture independently conceived that turned out to be aligned with where the industry moved. The difference is that the major players had teams and resources to finish their version; here the central piece remains pending: **real COCO** — the persistent, collective, and queryable registry of device capabilities.

That is not technical debt. It is the main hypothesis still unproven.

---

## Bottom line

The most relevant sentence in the document, and the one that carries the most weight seen from 2026:

> *"Hopefully knowledge will not vanish, it is not stored on devices but on a common collective unconsciousness. Can you deal with such an idea? Well, there is no need to. COCO will do it for you."*

In 2024, before MCP existed, the author had already understood that the problem was not making smarter devices — it was building the place where collective knowledge lives independently of any individual device. The industry reached the same conclusion under different names and with considerably more budget.

---

*Report generated by Claude Sonnet 4.6 · April 2026*
