# Keep in step (Switch device): read-only audit of what the data lets us merge (5 Dec 2026, Max)

Purpose: before any sync is built, record for every kind of data what identifies one item, whether it has an edited-time, and whether a deletion is remembered. No app code was changed. Source: the current add-only transfer (`mhxPlanMore`, `mhxApplyCore`) plus the stores it touches (`mhxKeysFor`) and the 212 `mh_*` settings keys.

| Data | Identity today | Edited-time | Remembered deletion | Gap for two-way sync |
|---|---|---|---|---|
| Daily log entries (`state.todayLog`, history `log`) | none per entry (a day is keyed by its `dd/mm/yy` date) | none | none | Needs a per-entry id and edited-time; a day cannot be merged whole without losing one side's entries |
| History days | date | none | none | Day-level merge is only safe once entries have ids |
| Strength log | `id` | none | none | Has ids; add edited-time and deletions |
| Recipes | `id` (collisions re-issued `xr...`) | none | none | Add edited-time and deletions |
| Food library | normalised name (`mhxLow(normalizeFoodName)`) | none | none (a "locked" flag exists for the transfer) | Name is the id, so a rename looks like delete + add; needs a stable id |
| Stock (cupboards) | `key` | `since`, ledger | removed list `mh_stock_removed` (with time, used for Undo) | Closest to ready: needs edited-time on changes and the removed list promoted to a durable tombstone list |
| Shopping list items and shops | none per item (matched by shop + name) | none | `mh_shop_undo` (last removal only) | Needs item ids and tombstones |
| Routines, supplements, symptoms, treatment defs | `_pkKey` (a derived key) | none | none | Stable ids needed; renames must not look like new items |
| Treatment log | signature (treatmentId, date, time, note) | none | none | Ids and edited-time |
| Lab results | date + values JSON | none | none | An edited value looks like a second result; needs ids |
| Settings (`mh_*`) | the key | none (only `mh_layout_base_at`) | n/a | Per-key edited-time, and a decision on which settings are per-device and never travel |
| Planned meals, tableware, week options | key or per set | none | none | Same pattern |

## What this means
1. Nothing has a general edited-time or durable tombstone, so every two-way merge today would resurrect deleted items or overwrite edits. The current transfer is safe only because it is add-only and shows a preview with Undo.
2. The first piece of groundwork is one shared helper: stamp `{id, edited}` on create and edit, and keep a `deleted: [{id, at}]` list per store. It can ship ahead of any sync and is invisible to users.
3. Daily log entries are the hard one: they have no id at all. Old entries need ids assigned once on load (deterministic from date + time + description so two devices agree), then new ones get random ids.
4. Per-device settings (theme, text size, notification times, device label) must be listed and excluded.
5. Everything above feeds the existing design in `roadmap.json` (id `switch-device`, status exploring, Premium). Decisions still open there are Pete's.

## Proposed order (nothing started)
1. Shared stamp-and-tombstone helper plus tests (no behaviour change).
2. Stable ids on stock, recipes, shopping items, definitions (retro-fit on load).
3. Log-entry ids with the deterministic retro-fit.
4. Per-key settings stamps and the per-device exclusion list.
5. Merge engine over change logs, preview first, Undo kept.
6. Pairing (short-lived code), the "Keep in step" switch, the mailbox. Premium gate last.


## Update 17 Dec 2026 (Pete): agreed order and scope
Family pantry share (roadmap id `family-pantry-share`) is the first user-visible use of this groundwork: shopping list, cupboards, ingredients and recipes only; no health data in a household link; personal log merge comes last because log entries need ids first. Pairing: short-lived code, ask sync (standing) or replicate (one-off copy), a visible list of linked devices with Stop sharing. Build order: 1 helper, 2 ids on stock/recipes/shopping/definitions, 3 pantry pairing and merge, 4 routines, 5 personal log.


## Update 17 Dec 2026 (later): step 2 done (v3.10.1858)
Correction to the table above: shopping items already had ids (`s<time><random>`); only imported ones could lack one. Now tracked for edits and deletions: shopping items, food library, supplement/symptom/treatment definitions, routines. Retro-fit ids are worked out from the data (shopping: shop + name; library: name), so two devices agree on items already there. Merge rules to remember for step 3: a food with a time-based `migrated_` id from before 1858 may differ between devices, so match foods by normalised name when ids differ; a tombstone only beats an item when its `at` is later than the item's edited-time.

## Update 17 Dec 2026 (later still): steps 3a and 3b-i done; an older helper set exists
- v3.10.1859 (3a): pure merge rules `mhSyncPlan` / `mhSyncApply` (p769). v3.10.1860 (3b-i): the transfer pack carries `sync` {store: {meta, tomb}} for the stores sent, and `mhxPlan` keeps a cleaned `plan.sync` (p770). Nothing merges with it yet.
- DUPLICATE, do not wire both: v3.10.1607 added unused helpers (`mhSyncStamp`, `mhTombAdd/List/Has/Clear` in `mh_tombs_<store>` keys, `mhSyncLegacyId`, test p623). The live design is the side keys `mh_sync_meta` / `mh_sync_tomb` (mhSyncTrack). Keep `mhSyncLegacyId` for step 5 (log entry ids from date + time + description); the tomb helpers can be retired once nothing needs p623.
- Still to build in 3b: use `plan.sync` in the review (add / update / remove lists with the existing preview and Undo), then pairing and a "linked devices" list.

## Update 17 Dec 2026 (evening): step 3b-ii done (v3.10.1861, p771)
Shopping list and recipes: the transfer review offers a tick (default off) to bring over the other phone's newer edits and removals; ids are linked (aligned) on matching items; Undo restores the sync notes too (`mh_sync_meta`/`mh_sync_tomb` are in `mhxKeysFor`). Not yet: cupboards (own rule), food library removals, pairing / standing sync / linked devices list, routines (step 4), log entries (step 5). The review text is English-only like the lines beside it (no translation keys added).

## Update 30 Dec 2026: cupboards and library removals done (v3.10.1965, p851)
Still to build: pairing / standing sync / linked devices list, routines (step 4), log entries (step 5). Adds still bring back an item you deleted if the other phone still has it (add-only rule, unchanged).
