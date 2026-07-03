// _TEMPLATE.js — copy this to .claude/workflows/<your-name>.js and build your pipeline.
//
// A workflow is a script the Workflow tool runs. It orchestrates sub-agents across
// named phases so a multi-step engagement runs the same way every time, with the
// governance gates baked in. Workflows need a Workflow-capable harness (e.g. Claude
// Code with orchestration) — see README.md in this folder. Delete these comments
// when you're done.
//
// The helpers the harness gives you (do NOT import them — they're in scope):
//   phase(name, fn)              — group work under a named phase (matches meta.phases).
//   agent(prompt, opts)          — spawn a sub-agent. opts: { schema, label, phase }.
//                                  Returns its result (parsed to `schema` if given).
//   parallel([ ...agent() ])     — run several agents at once; resolves to an array.
//   pipeline(items, s1, s2, ...) — run items through ordered stages (each stage a fn).

// meta MUST be a pure object literal — no imports, no function calls, no variables.
// The harness reads it statically to show your phases before running anything.
export const meta = {
  name: "your-workflow-name", // kebab-case, matches the file name
  description: "One line: what this workflow does, end to end.",
  phases: ["gather", "analyse", "validate", "report"], // your phase names, in order
};

// Optional: a shared output schema keeps agent results uniform and re-derivable.
const resultSchema = {
  type: "array",
  items: {
    type: "object",
    required: ["id", "detail", "amountInr"],
    properties: {
      id: { type: "string" },
      detail: { type: "string" },
      amountInr: { type: "number" },
    },
  },
};

// The default export is the workflow body. `input` carries whatever the caller passes
// (e.g. the client folder). Keep the phase order aligned with meta.phases.
export default async function run(input) {
  // ── Phase 1 · gather ──────────────────────────────────────────────────────
  const context = await phase("gather", async () => {
    return agent(
      `You are the Coordinator. Load memory/, confirm scope for ${input.clientFolder}, ` +
        `and post the plan. Return the context the later phases need.`,
      { label: "plan", phase: "gather" }
    );
  });

  // ── Phase 2 · analyse (fan out specialists in parallel) ───────────────────
  const results = await phase("analyse", async () => {
    return parallel([
      agent(`You are <specialist-a>. <task>.`, {
        schema: resultSchema,
        label: "specialist-a",
        phase: "analyse",
      }),
      agent(`You are <specialist-b>. <task>.`, {
        schema: resultSchema,
        label: "specialist-b",
        phase: "analyse",
      }),
    ]);
  });

  // ── Phase 3 · validate (maker–checker — keep this gate) ───────────────────
  const verdicts = await phase("validate", async () => {
    return agent(
      `You are the rules-validator. Re-derive each candidate independently from its ` +
        `cited evidence; enforce the two-source rule. Return a verdict per id.\n\n` +
        `${JSON.stringify(results.flat(), null, 2)}`,
      { label: "validate", phase: "validate" }
    );
  });

  // ── Phase 4 · report (STOP at the gate — never send/import here) ───────────
  return phase("report", async () => {
    return {
      verdicts,
      sendGate: "Should I share this? Should I send this to the client now?",
      note: "The workflow acts up to the gate, never through it. A human owns the yes.",
    };
  });
}
