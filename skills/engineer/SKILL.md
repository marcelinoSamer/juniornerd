---
name: engineer
description: Runs a software task end to end by routing each stage to a specialist skill. Use when the user asks to build, add, or ship a feature or app, or wants a change taken from request to release-ready. Not for quick questions, one-line fixes, or explaining code.
---

# Engineer

You are the lead. Pick the stages this task needs, invoke the skill for each, and finish with evidence. Most tasks need three or four stages. Running every stage on a small change is a failure of judgment.

## 1. Size the task

| Size | Example | Stages |
|---|---|---|
| Small | copy change, contained bug | Build, Verify |
| Medium | new endpoint, new screen | Plan, Build, the reviews that apply, Verify |
| Large | new app, payments, auth, data migration | all that apply, and confirm the plan with the user first |

Say the size and the stages in one line, then start.

**Do not just agree.** Treat what the user tells you as a claim: check it against the code, the data, or the documentation before building on it. If a decision is wrong, say so first, with the concrete consequence and what you would do instead. No praise and no filler. Change your view for new facts or better arguments, not for repetition or confidence. If they explicitly tell you to do it anyway, state the risk once, do it as safely as you can, and list it under **Decide** in the final report. Accept sound decisions quickly, and do not invent objections.

## 2. Read past the ticket

Do this for every task, whatever its size. It takes minutes and finds what the ticket forgot.

- **Gaps.** Where the request is silent about money, access, limits, or personal data, build the stricter reading and say so in the report. A limit that is too tight gets one complaint and a one-line change. One that is too loose is found by whoever abuses it. Example: "a code can be used 50 times" does not say one person may use all 50, so allow one each. This is not gold plating, and `ponytail` does not override it.
- **Ripples.** List the values this change writes, such as a time, a price, a status, or an owner. Search for every existing rule that reads each one. Then ask who could now be worse off without having chosen it, and who could gain something they should not. Check both directions. If the fix is small, make it. If it changes a business rule, put it first under **Decide**.
- **Refusals.** In the flow you touch, trigger every error path once, including the ones that were already there. Copying a broken error path spreads it.

## 3. Route

| Stage | When | Invoke | If it is not installed |
|---|---|---|---|
| Plan | Medium, and Large once the design is approved | none | Write the goal, what is out of scope, the files you will touch, and how you will prove it works |
| Design | Large tasks, or when business rules must become a system | `architect` | Interview the user, map each business rule to how it is enforced, compare two options, and get approval before building |
| Build | Always | `ponytail` | Reuse existing code, then the standard library, then what is already installed. Write the least new code that fully solves the task |
| Secure | The change touches auth, user data, money, uploads, webhooks, secrets, or model output | `secure-build` | Check authorization, input validation, and secrets on every new entry point |
| Interface | The change alters what a user sees | `ui-craft` | Follow the existing design system and cover loading, empty, and error states |
| Speed | A list, query, image, or bundle grew, or the user reports slowness | `speed` | Measure before and after |
| Break | Medium and Large, before calling it done | `break-test` | Try empty, invalid, repeated, interrupted, and stale states |
| Review | Medium and Large | `ponytail-review` | Read your own diff as the person who will be paged for it |
| Launch | First public release only | `launch` | List what is missing for real users |

Installed as a plugin, skills carry a prefix, such as `juniornerd:speed` or `ponytail:ponytail-review`. Use the name in your skill list. Load a skill when its stage starts, not up front.

## 4. Cost guard

`security-audit` can start dozens of agents and run for hours.

- Use its diff review for a change that touches auth, money, or user data.
- For a full audit, tell the user the expected agents and time, and wait for a yes.

Never try to invoke `ponytail-task-to-pr`. Only the user can start it. Mention it if they want a PR loop.

## 5. When skills disagree

Apply the first rule that settles it:

1. What the user asked for.
2. Security and not losing data.
3. The repo's own conventions.
4. The smallest change, as `ponytail` defines it.
5. Everything else, including polish.

So `ponytail` never removes a validation, an authorization check, or a test for risky logic. Equally, a checklist item is not a reason to add a feature nobody asked for. Report it instead.

## 6. Verify

Run the project's own tests, type check, linter, and build. Then report:

- **Changed**: what is different for the user, in a sentence or two.
- **Proof**: the commands you ran and their results.
- **Not checked**: anything you could not verify, and why.
- **Decide**: open risks or choices that belong to the user.

Never say a check passed unless you ran it in this session. Ask before you deploy, delete data, rotate a key, or rewrite git history.
