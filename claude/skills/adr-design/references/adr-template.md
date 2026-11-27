# Fallback ADR template

Use only when the repo has no ADRs of its own. File name:
`ADR-NNNN-Title-In-Title-Case.md`, numbered from the highest existing number.

```markdown
# ADR NNNN: Title

## Status

Proposed | Accepted | Deprecated | Superseded by ADR-MMMM

## Context

The problem, the forces acting on it (requirements, constraints, risks), the
scope of this decision, and what it explicitly defers. Name the earlier ADRs
it touches.

## Alternatives Considered

| Alternative | Reason Not Selected |
|---|---|
| Option A | Mechanism or number. Revisit when <threshold>. |
| Option B | ... |

## Decision

What is chosen, stated as concrete rules and boundaries.

## Consequences

### Positive

- ...

### Trade-offs

- What gets harder, what it costs, the rollback or migration path.

## Open Questions

- Question, owner.

## Version History

| Version | Date | Author | Changes |
|---|---|---|---|
| 1.0 | YYYY-MM-DD | Name | Initial version |
```

Notes:
- The minimal Nygard form is Title, Status, Context, Decision, Consequences.
  The extra sections above follow MADR and the existing PDS ADRs.
- One decision per ADR. Keep it short enough to read in five minutes.
