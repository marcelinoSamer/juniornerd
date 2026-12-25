---
name: speed
description: Finds and fixes slow pages, queries, and bundles by measuring first. Use when an app feels slow, a Lighthouse score is low, a list or query is growing, or the user asks to optimize performance.
---

# Speed

Measure, fix the largest cause, measure again. Do not work through the list in order.

1. **Baseline.** Record a number: Core Web Vitals, response time, query count, or bundle size. Test on a throttled mid-range phone profile.
2. **Locate.** Decide whether the time goes to the server, the network, or the browser.
3. **Fix the largest cause.**

| Where | Usual causes |
|---|---|
| Server | queries inside loops, missing index, unbounded lists, slow work inside the request that belongs in a background job |
| Network | no CDN, no caching of repeated requests, oversized images |
| Browser | large JavaScript bundle, unused packages, images below the fold loaded early, fonts from another origin, autoplaying video |

4. **Prove it.** Report before and after under the same conditions. Revert a change that did not help.

## Watch for
- Confirm an index with the query plan. Each index also slows writes.
- Never cache personal data in a shared cache. Decide how a cache entry expires before adding it.
- Do not lazy load the main image at the top of the page.
- A skeleton improves how the wait feels, not how long it is. Do not report it as a speedup.
