# Shipwright

A software engineer workflow for Claude Code. One skill sizes your task, then calls the right specialist skill at each stage: plan, build, secure, break, polish, ship.

## Install

**Claude Code** (installs Ponytail and Cloudflare's security audit too). From your terminal:

```
npx shipwright-skills
```

Or from inside a Claude Code session:

```
/plugin marketplace add marcelinoSamer/shipwright
/plugin install shipwright@shipwright
```

Already have Ponytail from its own marketplace? Uninstall that copy first, or it may load twice.

**Other agents** (Shipwright's own skills only, with built-in fallbacks for the rest):

```
npx skills add marcelinoSamer/shipwright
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

Shipwright itself is instructions only. It has no hooks or servers, and it collects and sends no data. If you add it from Claude's plugin directory instead of this marketplace, the outside skills are not included and Shipwright uses its built-in fallbacks.

## Contribute

Rules are open to change by pull request. See [CONTRIBUTING.md](CONTRIBUTING.md). Ideas behind the rules are credited in [SOURCES.md](SOURCES.md).
