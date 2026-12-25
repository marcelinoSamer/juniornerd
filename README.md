# Junior Nerd

A software engineer workflow for Claude Code. One skill sizes your task, then calls the right specialist skill at each stage: design, plan, build, secure, break, polish, ship.

## Install

**Claude Code** (installs Ponytail and Cloudflare's security audit too). From your terminal:

```
npx juniornerd
```

Or from inside a Claude Code session:

```
/plugin marketplace add marcelinoSamer/juniornerd
/plugin install juniornerd@juniornerd
```

Already have Ponytail from its own marketplace? Uninstall that copy first, or it may load twice.

**Other agents** (Junior Nerd's own skills only, with built-in fallbacks for the rest):

```
npx skills add marcelinoSamer/juniornerd
```

## Use

```
/juniornerd:engineer add team invites with email links
```

Or call one stage directly, such as `/juniornerd:break-test`.

| Skill | What it does |
|---|---|
| `engineer` | Sizes the task, routes each stage, settles conflicts between skills |
| `architect` | Interviews you, challenges your answers, and turns business rules into a system design |
| `secure-build` | Security rules for the code being written |
| `break-test` | Tests beyond the happy path and gives a ship or no-ship call |
| `ui-craft` | Interface, form, accessibility, and motion rules |
| `speed` | Measures, fixes the largest cause, measures again |
| `launch` | First public release check |

| Outside skill | Author | License | |
|---|---|---|---|
| [ponytail](https://github.com/DietrichGebert/ponytail) | Dietrich Gebert | MIT | installed with Junior Nerd |
| [security-audit](https://github.com/cloudflare/security-audit-skill) | Cloudflare | MIT | installed with Junior Nerd |
| [impeccable](https://github.com/pbakaus/impeccable) | Paul Bakaus | Apache 2.0 | optional: `/plugin install impeccable@juniornerd` |

Outside skills are pinned to a reviewed commit, so an upstream change reaches you only after a pull request here. Ponytail includes hooks that run in every session.

Junior Nerd itself is instructions only. It has no hooks or servers, and it collects and sends no data. If you add it from Claude's plugin directory instead of this marketplace, the outside skills are not included and Junior Nerd uses its built-in fallbacks.

## Contribute

Rules are open to change by pull request. See [CONTRIBUTING.md](CONTRIBUTING.md). Ideas behind the rules are credited in [SOURCES.md](SOURCES.md).

## License

MIT, except `skills/architect/references/system-design-primer.md` (CC BY 4.0, Donne Martin). `design-patterns.md` in the same folder is MIT, copyright Ilkka Seppälä. Each file carries its own notice.
