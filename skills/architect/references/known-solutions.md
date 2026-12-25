# Known solutions, laziest first

Find the problem. Take the first column that solves it. Move right only when the last column is true today, not someday.

| Problem | Start with | Step up to | Only when |
|---|---|---|---|
| Structure of the whole system | One app, clear modules, one relational database | Separate service for one module | That module must scale, deploy, or fail separately, and someone will run it |
| Two people take the same thing | Unique or exclusion constraint, or one conditional update | Row lock in a transaction | The check spans several rows |
| Overlapping time slots | Exclusion constraint on resource and time range | Short hold with an expiry | People need time to pay |
| Same request or webhook arrives twice | Unique key on the request or event id | Stored result returned on repeat | The caller needs the same answer back |
| Save data and also notify or call out | Save first, then a job from a table in the same transaction (outbox) | Message broker | Several systems consume the events |
| Slow work inside a request | Background job on the existing database | Dedicated queue | The job table measurably slows the database |
| Outside service fails | Timeout, limited retries with a growing delay, clear message | Circuit breaker | Its failures take your app down with it |
| Money across two systems | Record each state change, reconcile daily against the provider | Saga with compensating steps | More than two systems must agree |
| Balance or stock history is disputed | Append-only ledger table, balance derived | Event sourcing | The history itself is the product |
| Slow reads | Index, then fix the query | Cache with a stated expiry | Measured, and slightly old data is acceptable |
| Reports slow the app | Run them off-peak, or a summary table | Read replica | Reports must be near live |
| Search | Database full-text search | Search engine | Ranking, typos, or languages it cannot handle |
| Live updates | Refresh or poll every few seconds | Server-sent events, then WebSockets | Seconds matter, or both sides talk |
| Many customers, separate data | Tenant id on every row plus row level security | Database per tenant | Contract or law demands it |
| Who may do what | A few fixed roles checked on the server | Policy rules | Permissions depend on the record or relationship |
| Swapping a provider | One module that wraps it | Several adapters | A second provider is actually signed |
| Offline use | Queue writes on the device, server decides conflicts | Full sync engine | People edit the same record offline |
| Files | Object storage with signed links | CDN | Files are public and users are far away |
| Risky change to a live system | Feature flag, expand then contract the schema | Run old and new side by side | A mistake cannot be rolled back |

## Smells of overengineering

- A component named before the problem it solves
- More services than people on the team
- "In case we need it later" with no date or number
- An interface with one implementation
- A cache added before anyone measured
- A pattern chosen because it is known, not because something hurts
