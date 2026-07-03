---
name: workflow-builder
description: Scaffold a new workflow that orchestrates the desk's sub-agents across phases. Use when the user says "create a workflow that does X", "build a pipeline for Y", or wants to automate a repeatable multi-step engagement. Interviews for the phases, then writes a correct .claude/workflows/<name>.js from the template.
---

# Workflow Builder — scaffold a governed pipeline, correctly

Use this when the firm wants a **new workflow** — a script the Workflow tool runs to orchestrate sub-agents across named phases. Your job is to interview briefly, then write a valid `.claude/workflows/<name>.js` that keeps the desk's governance intact. Match `.claude/workflows/_TEMPLATE.js` and the working example `audit-engagement.js`.

## First, be honest about the harness
Workflows need a **Workflow-capable harness** (e.g. Claude Code with orchestration). The helpers (`phase`, `agent`, `parallel`, `pipeline`) are provided by that runtime — a workflow is not plain Node and won't run under `node file.js`. Say this to the user up front. If they don't have the Workflow tool, point them to running the desk from chat via the Coordinator instead.

## Step 1 — Interview (brief)
1. **Goal** — what does the pipeline do, end to end? (→ `meta.description`.)
2. **Phases** — the ordered steps (e.g. plan → fan-out → validate → report). (→ `meta.phases`.)
3. **Which agents** run in which phase, and **which run in parallel**?
4. **Output schema** — do results need a fixed shape so they're re-derivable and totalable?
5. **Gates** — confirm it stops at the send/import gate and never sends or imports inside the workflow.

## Step 2 — Write `.claude/workflows/<name>.js`
The file MUST have these two parts, exactly:

```js
// 1) meta — a PURE object literal (no imports, no function calls). The harness reads
//    it statically to list phases before running anything.
export const meta = {
  name: "<kebab-name>",            // matches the file name
  description: "<what it does, end to end>",
  phases: ["plan", "fan-out", "validate", "report"],
};

// 2) the body — default-export run(input) that calls the runtime helpers:
export default async function run(input) {
  const context = await phase("plan", async () => {
    return agent("You are the Coordinator. ...", { label: "plan", phase: "plan" });
  });
  const results = await phase("fan-out", async () =>
    parallel([
      agent("You are <specialist-a>. ...", { schema, label: "a", phase: "fan-out" }),
      agent("You are <specialist-b>. ...", { schema, label: "b", phase: "fan-out" }),
    ])
  );
  const verdicts = await phase("validate", async () =>
    agent("You are the rules-validator. Re-derive each candidate ...", { label: "validate", phase: "validate" })
  );
  return phase("report", async () => ({
    verdicts,
    sendGate: "Should I share this? Should I send this to the client now?",
  }));
}
```

The helpers you may call (do NOT import them — the harness injects them):
- `phase(name, fn)` — group work under a named phase (must match `meta.phases`).
- `agent(prompt, { schema, label, phase })` — spawn a sub-agent; returns its result (parsed to `schema` if given).
- `parallel([ ...agent() ])` — run agents at once; resolves to an array.
- `pipeline(items, stage1, stage2, ...)` — push items through ordered stages.

Rules that keep it valid and governed:
- `meta` stays a pure literal; `meta.phases` matches the phase names in the body.
- Reference agents by the `name` in their `.claude/agents/*.md` file.
- **Always keep a maker–checker validate phase** and **end at the gate** — never send or import inside a workflow. The workflow acts up to the gate, never through it.
- Keep it simple and correct over clever. Don't invent helpers or hooks the runtime doesn't provide.

## Step 3 — Report back
State: the file path created, `meta.name`/`description`/`phases`, which agents run where (and in parallel), that it stops at the gate, and the one-line note that it requires a Workflow-capable harness.
