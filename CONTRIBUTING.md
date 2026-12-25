# Contributing

## Good pull requests
- Change one rule or one skill.
- Show a prompt where Claude does the wrong thing today, and the result with your change.
- Name a source that others can check. A reel or post is fine as a lead, but back a technical claim with documentation, a standard, or a test.
- Replace or tighten a rule before adding one. Every line costs context for every user.

## What gets declined
- Rules Claude already follows without being told
- "Best tool" picks with no stated tradeoff
- Text copied from a post, course, or another skill
- Scripts that download code, send data out, or read credentials

## Add or edit a skill
1. Put it in `skills/<name>/SKILL.md`, with `name` matching the folder.
2. Write the description as what it does and when to use it. That line decides whether Claude loads it.
3. Keep it under 150 lines. Move detail to a file beside it.
4. If it is a new stage, add a row to the routing table in `skills/engineer/SKILL.md`, with a fallback.
5. Add your source to `SOURCES.md`.
6. Run `python3 scripts/validate.py`.

Test locally from the repo's parent folder:

```
claude plugin marketplace add ./juniornerd
claude plugin install juniornerd@juniornerd
```

## Add or update an outside skill
Link to it, never copy it in. Pin the full commit `sha` in `.claude-plugin/marketplace.json`. In the pull request, link the upstream diff and say what its hooks and scripts do. These changes need a maintainer's review because skills run with the user's permissions.

By contributing you agree to license your work under MIT.
