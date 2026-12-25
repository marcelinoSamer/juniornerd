# Shipwright

A software engineer workflow for Claude Code. One skill sizes your task, then calls the right specialist skill at each stage: plan, build, secure, break, polish, ship.

## Install

**Claude Code plugin** (installs Ponytail and Cloudflare's security audit too):

```
/plugin marketplace add YOUR_USERNAME/shipwright
/plugin install shipwright@shipwright
```

Already have Ponytail from its own marketplace? Uninstall that copy first, or it may load twice.

**Other agents** (Shipwright's own skills only, with built-in fallbacks for the rest):

```
npx skills add YOUR_USERNAME/shipwright
```

## Use

```
/shipwright:engineer add team invites with email links
```

Or call one stage directly, such as `/shipwright:break-test`.

| Skill | What it does |
|---|---|
| `engineer` | Sizes the task, routes each stage, settles conflicts between skills |
| `secure-build` | Security rules for the code being written |
| `break-test` | Tests beyond the happy path and gives a ship or no-ship call |
| `ui-craft` | Interface, form, accessibility, and motion rules |
| `speed` | Measures, fixes the largest cause, measures again |
| `launch` | First public release check |

| Outside skill | Author | License | |
|---|---|---|---|
| [ponytail](https://github.com/DietrichGebert/ponytail) | Dietrich Gebert | MIT | installed with Shipwright |
| [security-audit](https://github.com/cloudflare/security-audit-skill) | Cloudflare | MIT | installed with Shipwright |
| [impeccable](https://github.com/pbakaus/impeccable) | Paul Bakaus | Apache 2.0 | optional: `/plugin install impeccable@shipwright` |

Outside skills are pinned to a reviewed commit, so an upstream change reaches you only after a pull request here. Ponytail includes hooks that run in every session.

## Contribute

Rules are open to change by pull request. See [CONTRIBUTING.md](CONTRIBUTING.md). Ideas behind the rules are credited in [SOURCES.md](SOURCES.md).
