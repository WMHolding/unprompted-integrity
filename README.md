# Unprompted integrity

**Status: early.** This is a long research programme at its beginning. There are no results yet.

## Question

An always-on agent is woken by a schedule or an event, and no person has just asked it for anything. Where can a trustworthy plan come from, and what can be guaranteed when the event itself carries untrusted content?

## Why it matters

Defences that plan before reading untrusted data take the plan from the user's request. An agent that nobody prompted has no such request to rely on.

## Prior work

The starting points are CaMeL (Debenedetti et al., 2025), FIDES (Costa et al., 2025), SPA (arXiv 2608.27234), Sleeper Channels and Provenance Gates (arXiv 2605.13471) and PACE (arXiv 2610.01349). The literature review is in progress, and we make no claim of novelty until it is published here with its search log.

## Method

Plans come only from standing instructions that a person approved. Event content may fill the arguments an instruction marks as data and can do nothing else. The [problem statement](docs/PROBLEM.md) gives the threat model, and the [roadmap](ROADMAP.md) lists what remains.

## Results

No results yet.

## Limitations

The prototype runs fixed plans only. It has been tested with unit tests and not against a benchmark or an adaptive attacker.

## How to reproduce

Python 3.10 or later, with no other dependencies.

```
python -m unittest discover -s tests
```

## Licence

Code is under Apache-2.0 and data under CC BY 4.0.
