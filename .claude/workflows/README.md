# Workflows — the desk as a repeatable pipeline

A **workflow** is a script the Workflow tool runs. It orchestrates the desk's sub-agents across named **phases** so a whole engagement runs the same way every time — plan, fan out the data-lane specialists in parallel, validate (maker–checker), synthesise, and stop at the gates. Where a *skill* teaches one role its method and an *agent* is one specialist you spawn, a *workflow* wires the roles together into one governed run.

## Heads-up: workflows need a Workflow-capable harness

Workflows run on a harness that provides the orchestration runtime — **Claude Code with orchestration**, or another Workflow-capable host. The helpers a workflow calls (`phase`, `agent`, `parallel`, `pipeline`) are provided by that runtime; they are **not** plain Node.js, so `node audit-engagement.js` will not run one. If your setup doesn't have the Workflow tool, the desk still works exactly as documented in `CLAUDE.md` — just drive it by asking the Coordinator in chat instead. Nothing here is required to run an engagement; workflows just make a run one-command and identical every time.

## What's here

- **`audit-engagement.js`** — a complete, working example: the desk end to end. Fans out the four data-lane specialists in parallel with a shared findings schema, runs the Auditor to re-derive every finding, then synthesises and drafts the owner memo — halting at the send and import gates. Read it as the reference for how the pieces fit.
- **`_TEMPLATE.js`** — a commented skeleton to copy for your own pipeline.

## The shape of a workflow

Every workflow file has two parts:

1. **`export const meta = { name, description, phases: [...] }`** — a *pure* object literal (no imports, no function calls). The harness reads it statically to list your phases before running anything.
2. **A default-export `run(input)` body** that calls the runtime helpers:
   - `phase(name, fn)` — group work under a named phase (must match a name in `meta.phases`).
   - `agent(prompt, { schema, label, phase })` — spawn a sub-agent; returns its result, parsed to `schema` if you pass one.
   - `parallel([ ...agent() ])` — run several agents at once; resolves to an array of their results.
   - `pipeline(items, stage1, stage2, ...)` — push items through ordered stages.

## How to add and run one

1. Copy `_TEMPLATE.js` to `.claude/workflows/<your-name>.js` (or ask the **workflow-builder** skill — say *"create a workflow that does X"* and Claude scaffolds it for you).
2. Fill in `meta` and the phases. Keep the **maker–checker validate phase** and end at the **gate** — never send or import inside a workflow.
3. Run it with the Workflow tool (e.g. in Claude Code, invoke the workflow by name and pass the client folder as input). The harness executes each phase in order and shows progress per phase.

Keep workflows correct over clever: a readable pipeline that always stops at the gate beats a fancy one that skips them.
