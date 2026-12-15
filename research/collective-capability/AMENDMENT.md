# Live panel feasibility and table labels

16 December 2026 · After the first run, before repeating it

The run at `e51341060643633ab67f531ff53c39fe0eb58782` produced the ring and
ranking tables. The growth calculation stopped when checking the live
series, before writing either growth table. The main panel had been
computed in memory. I had seen the published snapshots and the ranking
and some ring results, but no generated reach values.

From July 2023 to January 2024 the live series adds 5,348 arcs but only
514 net nodes. Balancing degrees requires 208 nodes with 11 targets and
306 with 10. Eight distinct roots cannot support that construction.
Use the smallest sufficient root count, **11**, for all three wiring
rules in the live sensitivity. Keep eight in the main panel. The net
increase need not equal actual arrivals or additions to new packages.

The introduction and post-withdrawal summaries also used the same
field name. Keep the second as `delta_per_origin` and label the first
`intro_delta_per_origin`. Label the introduction's relative change too.
This affects presentation only. All other choices stand.
