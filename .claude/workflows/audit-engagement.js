// audit-engagement.js — the desk, end to end, as a governed workflow.
//
// This mirrors the manual run in CLAUDE.md: plan → fan out the four data-lane specialists in
// parallel → maker–checker validation → synthesis + owner-memo draft → STOP at the
// send/import gates. A person still owns every consequential action; the workflow
// only automates the work UP TO each gate, never through it.
//
// Runs on a Workflow-capable harness (e.g. Claude Code with orchestration). See
// README.md in this folder. Each agent() call spawns the matching sub-agent from
// .claude/agents/. Pass the client folder in as `input.clientFolder`.

// meta MUST be a pure object literal (no imports, no function calls) so the harness
// can read the phase list without executing the body.
export const meta = {
  name: "audit-engagement",
  description:
    "Run one client's audit end to end: fan out the four data-lane specialists in parallel, " +
    "validate every finding (maker–checker), then synthesise and draft the owner memo — " +
    "stopping at the send and import gates.",
  phases: ["plan", "fan-out", "validate", "synthesise", "gate"],
};

// The shape every specialist returns. Keeping it uniform lets the Validator re-derive
// each finding and lets synthesis total the exposure without guessing field names.
const findingSchema = {
  type: "array",
  items: {
    type: "object",
    required: ["id", "lane", "rule", "evidence", "amountInr", "sources"],
    properties: {
      id: { type: "string" }, // e.g. "ACC-01", "GST-03"
      lane: { type: "string" }, // accountant | gst | forensic | vendor-payroll
      rule: { type: "string" }, // the control breached, in words
      evidence: { type: "string" }, // exact voucher/invoice/row ids + amounts
      amountInr: { type: "number" }, // ₹ exposure (or ITC at risk)
      sources: { type: "array", items: { type: "string" } }, // ≥2 files (two-source rule)
    },
  },
};

// A validator verdict re-derives each candidate independently.
const verdictSchema = {
  type: "array",
  items: {
    type: "object",
    required: ["id", "verdict", "recomputedInr"],
    properties: {
      id: { type: "string" },
      verdict: { type: "string", enum: ["VALIDATED", "REJECTED"] },
      recomputedInr: { type: "number" },
      note: { type: "string" }, // reason on REJECTED; "VALIDATED ×3 fields" for collusion
    },
  },
};

export default async function run(input) {
  const client = input.clientFolder; // e.g. "clients/acme/FY25" or "sample-case/"

  // ── Phase 1 · Plan ────────────────────────────────────────────────────────
  // Coordinator loads memory, confirms the client is on the roster, ties the
  // books, and posts the one-screen plan. If the books don't tie, that is
  // finding number one and the Coordinator says so here.
  const plan = await phase("plan", async () => {
    return agent(
      `You are the Coordinator. Load memory/ first, confirm ${client} is on the roster, ` +
        `apply this client's approval limit and materiality, tie the books ` +
        `(TB Dr==Cr; day-book ≈ TB; bank-book ≈ statement), and post the one-screen plan. ` +
        `Return the tie-out result and the client's thresholds.`,
      { label: "coordinator-plan", phase: "plan" }
    );
  });

  // ── Phase 2 · Fan-out ─────────────────────────────────────────────────────
  // The four data-lane specialists run at the same time, each locked to its lane. Every
  // one returns findings in the shared schema. parallel() waits for all of them.
  const specialistResults = await phase("fan-out", async () => {
    return parallel([
      agent(
        `You are the accountant sub-agent. Lane: day-book + ledgers/ only. Tie the books, ` +
          `then flag duplicate vouchers, payments structured under the approval limit ` +
          `(${plan.approvalLimit ?? "per memory"}), and out-of-pattern dates. ` +
          `Compute from raw rows; cite voucher ids. Return candidate findings.`,
        { schema: findingSchema, label: "accountant", phase: "fan-out" }
      ),
      agent(
        `You are the indirect-tax-manager sub-agent. Lane: registers/ only. Reconcile purchase ` +
          `register ↔ GSTR-2B (total ITC at risk), sales ↔ GSTR-1, and tie tax to 3B. ` +
          `Return candidate findings with per-invoice ITC at risk.`,
        { schema: findingSchema, label: "indirect-tax-manager", phase: "fan-out" }
      ),
      agent(
        `You are the forensic-analyst sub-agent. Lane: day-book + bank statements only. ` +
          `Hunt round-trip payment→credit pairs (near-equal amount back within 3–15 days) ` +
          `and build each evidence chain with both UTRs. Return candidate findings.`,
        { schema: findingSchema, label: "forensic-analyst", phase: "fan-out" }
      ),
      agent(
        `You are the vendor-payroll-crosscheck sub-agent. Lane: masters + bank statements ` +
          `only. Join vendor master ↔ employee-payroll ↔ bank on bank a/c, IFSC, and address. ` +
          `Assert collusion ONLY when all three match (three-field test); confirm the money ` +
          `moved. Return candidate findings, near-misses as leads only.`,
        { schema: findingSchema, label: "vendor-payroll-crosscheck", phase: "fan-out" }
      ),
    ]);
  });

  // Flatten the four specialists' arrays into one candidate list for the Validator.
  const candidates = specialistResults.flat();

  // ── Phase 3 · Validate (maker–checker) ────────────────────────────────────
  // The Auditor is a SEPARATE pair of eyes: it re-derives every candidate
  // from its cited evidence. No finding exists until it passes here. Rejected
  // findings are kept, logged as rejected — that is the control working.
  const verdicts = await phase("validate", async () => {
    return agent(
      `You are the auditor sub-agent (maker–checker). Re-derive EACH candidate ` +
        `independently from its cited evidence — do not trust the specialist's number. ` +
        `Enforce the two-source rule and the three-field collusion test; re-add every ₹. ` +
        `Return one verdict per id.\n\nCandidates:\n${JSON.stringify(candidates, null, 2)}`,
      { schema: verdictSchema, label: "auditor", phase: "validate" }
    );
  });

  const validatedIds = new Set(
    verdicts.filter((v) => v.verdict === "VALIDATED").map((v) => v.id)
  );
  const validatedFindings = candidates.filter((c) => validatedIds.has(c.id));

  // ── Phase 4 · Synthesise ──────────────────────────────────────────────────
  // Coordinator writes the findings sheet (validated rows only), prepares the
  // rectification import file (prepared, NOT posted), and the CRM drafts the memo.
  const draft = await phase("synthesise", async () => {
    return agent(
      `You are the Coordinator, then the client-relationship-manager. Using ONLY these ` +
        `validated findings, write findings-sheet.csv, prepare the rectification import ` +
        `file (do NOT post it), and draft the owner memo in plain language, led by ₹ ` +
        `exposure. Every figure must trace to a validated finding.\n\n` +
        `Validated findings:\n${JSON.stringify(validatedFindings, null, 2)}`,
      { label: "synthesis-and-memo", phase: "synthesise" }
    );
  });

  // ── Phase 5 · Gate ────────────────────────────────────────────────────────
  // The workflow STOPS here. It does not send and does not import. It surfaces
  // the two gate questions verbatim and returns the drafts for a human to own.
  return phase("gate", async () => {
    return {
      sendGate: "Should I share this? Should I send this to the client now?",
      importGate: "The rectification entries are ready to import — pending your sign-off.",
      memoDraft: draft, // held — never sent by the workflow
      verdicts, // full maker–checker record, validated + rejected
      note: "Both gates are open questions for the human. The workflow acts up to the gate, never through it.",
    };
  });
}
