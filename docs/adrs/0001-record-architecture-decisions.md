# 0001. Record architecture decisions

- Status: Accepted
- Date: 2026-11-21

## Context

Producing the book involves choices that are expensive to reverse: trim size, printer, artwork format, and the build pipeline. Printer and store requirements also change over time, so the reasons for a choice need to be recoverable later, together with the date the facts were checked.

## Decision

Record each significant decision as a numbered ADR in `docs/adrs/`. Keep the supporting facts in dated notes under `docs/research/`. Keep pending decisions in `docs/open-decisions.md` until they are made.

The format and rules are in the [ADR README](README.md) and [template](template.md).

## Alternatives considered

| Alternative | Why not |
|---|---|
| One planning document | Mixes facts, recommendations, and decisions, and gives no way to see what was agreed or when |
| No written record | The research took many official sources to assemble and would have to be repeated |

## Consequences

- A decision is not final until its ADR is marked Accepted.
- Research and decisions can be updated independently: new facts get a new dated note, and a changed decision gets a new ADR.
- Each new decision costs a short file and one index row.

## Verification

Not applicable. This record sets a convention.
