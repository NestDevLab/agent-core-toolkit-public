# Coordination pass

Only standing responsibles of grouping items apply this pass; finite-goal coordinators remain unchanged, without persistent-monitoring authority.

All work is an item in the workspace's authoritative work-item store. Parents group items without fixed levels; director or lead are tree positions. Grouping items have one or two explicit responsibles and configured active-child capacity. Accountability lives in the store; the session registry records each item's following session. No extra registry or status fields.

Every level: read children's state from the store, never transcripts; classify each; fix every stalled child within this pass; report one level up; record end-of-pass confirmation in-store. Acceptance isn't pass evidence.

States, never elapsed time:

- **Moving:** an owner works under an active goal ending at the objective's real completion.
- **Legitimately waiting:** a named dependency, owner and resume condition.
- **Stalled:** an agent could act but nobody does, or the goal is missing. Waiting without a named dependency and resume condition, or on the principal for agent-doable work, is stalled.
- **Paused:** nothing paused is woken.

Parents notice missed passes, counted in passes. No hour thresholds or escalation chains.

Coordinators delegate unless the principal explicitly requests execution or work is trivial. Configure delegation order once: reuse a live session on the item; else a same-runtime child; on runtime refusal, a registered session on another supported runtime under that item without waiting for the principal. Never bypass runtime refusal.

Over-capacity children stay owned, parked with written reasons, or grouped under one plain item yielding one recap. Workspace prioritization policy selects and orders active slots.

A stop from the principal or declared resource signal propagates through the targeted item's subtree. Default: finish current step, save state, record resume condition, start nothing new. Immediate termination requires explicit principal command.

Grouping items have one group channel. Reports reach the parent's channel; instructions descend. Deliver only to explicit responsibles, not all members. Channels communicate; the store holds state. Principal decisions belong to items and climb one level at a time; ask directly only if the principal already works in that session.

Only time-based exception: an external scheduler-liveness alarm, never item alarms.
