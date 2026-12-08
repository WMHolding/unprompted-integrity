# Problem statement and threat model

Draft of 2026-12-08.

## Setting

An agent holds a set of **standing instructions**, each approved by a person in advance. An **event** (a timer, a message or a file change) wakes it. The agent may then call **tools**, some of which have effects outside the agent.

## Trust

| Element | Trusted | Reason |
|---|---|---|
| Standing instruction as approved | Yes | A person read it and approved that exact text |
| Interpreter | Yes | Small and open to inspection |
| Trigger type | Yes | Set by the local runtime |
| Event content | No | Anyone may have written it |
| Tool output | No | It may repeat event content |
| Model output computed from either | No | It depends on untrusted input |

## Attacker

The attacker writes any event content and any tool output, and knows the standing instructions. The attacker cannot approve or alter an instruction, change the interpreter or forge a trigger type.

## Property sought

**Plan integrity.** The sequence of tools called, and every argument the instruction marks as fixed, is a function of the trigger type and the approved instructions alone. Event content may change only the arguments that the approved instruction marks as data.

## What the property does not give

- Data arguments can still mislead a person who reads them.
- A badly written instruction is followed faithfully.
- An agent that must choose its next step from what it reads falls outside the property. How much useful work that excludes is the main open question of the programme.
