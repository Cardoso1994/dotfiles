---
name: adr-design
description: Plans system design and architecture decisions and records them as Architecture Decision Records (ADRs). Use when the user asks for a design, plan, architecture, "approach", trade-off analysis, "which option", "how should we build", or an ADR, or when a choice will be hard to reverse (data store, retrieval route, auth model, repo or infra layout, build vs buy, model or service selection). Discovers the repo's existing ADR conventions, frames the decision, compares alternatives, drafts the ADR for approval, and saves it untracked. Not for tiny reversible choices, code-level refactors, or validating a research idea (use research-advisor first, then this skill to record the outcome).
---

# ADR-driven system design

An ADR records one decision: the problem, the options weighed, what was
chosen, and what it costs. Design work in this skill ends in an ADR, not in a
chat summary. The ADR is the deliverable and the handover artifact.

## When an ADR is warranted
Write one when the decision is expensive to reverse, crosses components or
teams, constrains later work, or will be asked about again ("why did we do
it this way?"). Skip it for local, reversible choices; say so and just
proceed.

## Step 0. Discover conventions (silent, read-only)
Do not impose a template over the repo's own.
1. Find the ADR directory (`docs/adrs/`, `docs/adr/`, `adr/`, `doc/arch/`).
   Read its `README.md` or index, then the two most recent ADRs.
2. Copy from them: file naming and numbering, heading set and order, status
   vocabulary, language style, Version History or supersession policy
   (some repos update in place instead of superseding), and whether the
   index table must be updated.
3. Take the next number from `ls`, not from the index (indexes go stale).
4. Read the requirements, SOW, memory notes and earlier ADRs that bear on the
   decision. List which prior decisions this one touches.
5. If no ADRs exist, use `references/adr-template.md`.

## Step 1. Frame the decision
Before proposing anything, write back 3-6 lines to the user:
- the **outcome** wanted, separate from any method already suggested;
- the **scope**: what this decision covers and what it explicitly defers
  (state how deferred parts must plug in later without rework);
- the **drivers**: requirements, constraints, risks, deadlines, cost limits;
- the **settled decisions** that bear on it.
Ask only about genuine ambiguity, in one question. Otherwise proceed and let
the user correct.

## Step 2. Alternatives
- Generate at least three routes at the outcome level: a trivial baseline,
  the obvious approach, and one the user did not mention. Include
  "do nothing" when it is a real option.
- Compare on the dimensions that matter for this decision (correctness,
  cost, operational load, reversibility, security, fit with existing
  decisions). Name the mechanism and the number, not impressions.
- Record why each rejected option was rejected, and the condition under which
  it should be revisited (a threshold, not "later").
- Recommend one, say what would change the recommendation, and stop for the
  user's input before drafting if the choice is genuinely open.

## Step 3. Verify before it is written
The ADR is read by people who were not in the session.
- Every factual claim about a service, API, limit or price is checked against
  an authoritative source. Anything involving AWS goes through the AWS
  Knowledge MCP tools first.
- Numbers about the user's own system (counts, sizes, costs) come from
  project data or are marked as estimates with their basis.
- Mark unknowns as `TODO:` or open questions with an owner. Do not fill gaps
  with plausible text.
- Check the claim against a complete working example, not only that the
  feature exists.

## Step 4. Draft and approve
Present the draft in the repo's format. Typical sections, adapted to the repo:
Status, Context, Alternatives Considered, Decision, Consequences (positive
and trade-offs), Open Questions, Version History. Decision text states rules
and boundaries concretely, in the active voice. Consequences list what gets
harder as well as what gets easier.

Save only after the user approves the draft:
- path and name per the repo convention;
- **untracked**: no `git add`, no commit, no push, unless asked;
- status `Proposed` until the user says it is accepted;
- update the index table only if the repo keeps one, and tell the user.

Markdown is hard-wrapped at 80 characters, except tables, code blocks,
headings and bare URLs. No AI attribution lines anywhere in the file.

## Step 5. Keep it true
- When a decision changes, update in place or supersede, whichever the repo
  does. Append to Version History when the repo has one.
- Link ADRs to each other by number when one constrains another.
- If implementation contradicts the ADR, flag it and ask whether the ADR or
  the code is wrong.

## Quality bar (check before presenting)
- A new reader can state the problem, the choice and the rejected options
  from the ADR alone.
- The decision is one decision. Split it if it is two.
- Each rejected alternative has a reason and a revisit condition.
- Scope boundary and deferred work are explicit.
- Consequences include costs, risks and migration or rollback path.
- No claim without a source or a data basis.

## Relation to other skills
- `research-advisor`: use first when the idea itself is unproven. Its Stage 5
  memo feeds the ADR's Context and Alternatives.
- `sow-reviewer`: ADRs are evidence it reads; keep ADRs consistent with the
  SOW's commitments and flag where they diverge.
- `aws-well-architected-review`: use after the ADR is drafted to stress-test
  AWS designs against the pillars.
