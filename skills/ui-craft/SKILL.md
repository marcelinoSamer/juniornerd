---
name: ui-craft
description: Practical interface rules for web and mobile screens. Use when building or reviewing a page, form, component, navigation, or animation, or when the user says a UI looks generic, unfinished, or AI-made.
---

# UI craft

The project's design system wins over everything here. If `impeccable` is installed and the task is mainly visual design, use it for direction and use this list as the final check.

## Every screen
- One primary action, in a consistent place.
- Design loading, empty, error, and success, not only the full state. An empty state says what to do next.
- Every control reacts to a press within about 100 ms, even if the work takes longer. Aim to show a result within about 400 ms.
- For long waits, show real progress. Show time left only if you can estimate it.
- Update optimistically only when failure is rare and easy to undo. Roll back visibly if the server refuses. Never do this for payments.
- Show the common options first and keep the rest one step away.
- Follow platform conventions for navigation. Unusual patterns need a reason beyond looking different.

## Forms
- Labels sit above inputs. A placeholder is not a label.
- Validate a field when the user leaves it, not on every keystroke.
- Accept messy input, such as spaces in a phone or card number, and clean it up yourself.
- Errors say how to fix the problem and are linked to the field.
- Explain why a button is disabled, or leave it enabled and validate on submit.
- Show the step count in multi-step flows, and keep what the user typed.
- Keep destructive actions away from the main one. Confirm or allow undo.

## Accessibility
- Keep a visible focus ring and full keyboard access.
- Meet WCAG AA contrast.
- Never rely on color alone for state or urgency.
- Make touch targets at least 44 px, even when the icon is smaller.

## Finish
- No horizontal scrolling on small screens, and no wrapped button labels.
- Limit text to about 65 characters per line. Avoid thin weights at small sizes.
- Use `svh` instead of `vh` for full-height mobile sections.
- Restore scroll position when the user goes back.

## Motion
- Keep interface animation under 300 ms, eased, and on transform and opacity.
- The more often an action happens, the less it should animate.
- Respect `prefers-reduced-motion`.

## Do not
- Fake progress, urgency, reviews, or scarcity.
- Add an effect only because it looks impressive.

Check the result in a real browser at a phone width and a desktop width. If you could not, say so.
