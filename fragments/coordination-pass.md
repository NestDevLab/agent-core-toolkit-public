# Coordination pass

Only standing grouping-item responsibles apply this pass. Finite-goal coordinators gain no persistent-monitoring authority.

The authoritative work-item store holds all work. Parents group items without fixed levels. Each grouping item has one or two explicit responsibles and an active-child limit. Reuse existing owner, next-action, waiting-condition and log fields, and the registry's role record. Add no registries or status fields.

A following session is the item's responsible session in the workspace's session registry. A group channel is the workspace's shared conversation for an item's responsibles and its children's responsibles. If either facility is missing, record the information on the item and report the gap without inventing facilities.

Each grouping-item responsible owes a pass when its trigger fires or its parent requests one. Read children's states from the store, not transcripts. Classify by state, never elapsed time. Classification follows this ordered decision list; the first matching rule wins, so classes are mutually exclusive:

1. **Terminal:** Done, cancelled or archived children are excluded.
2. **Paused:** An explicit stop recorded on the child or an ancestor keeps it paused. Never wake it.
3. **Parked:** A child awaiting an active slot as defined below stays parked.
4. **Missed pass:** A child grouping item whose pass is due and unconfirmed, as defined below, is stalled.
5. **Legitimately waiting:** The item names a dependency no agent in the workspace can satisfy now, that dependency's owner and a resume condition. A valid wait needs no active goal. Waiting on the principal for work an agent could do is invalid.
6. **Moving:** An owner is working under an active goal whose end condition is the objective's real end.
7. **Stalled:** Everything else is stalled.

The parent judges missed passes from store records only, applying the Missed pass rule above. A child grouping item's pass is due only after a recorded trigger occurrence or parent request. Its pass is missed if its latest dated confirmation is older than that occurrence or absent. Without a recorded occurrence, the pass is not due; do not judge the child. On the parent's first pass, or without workspace trigger records, the parent records a pass request on the child and judges it at the parent's next pass. Transport acceptance of a message is not a confirmation. Address every stalled child, report one level up, and record a dated confirmation on the grouping item. Use no hour thresholds or escalation chains.

Coordinators delegate unless the principal requests execution or the work is trivial. The delegation order is defined in one place in the workspace configuration, and the executor is chosen again for each assignment. Reuse a live session on the item; otherwise prefer a same-runtime child. If capability or availability prevents the preferred transport starting a child this turn, use another supported transport authorized for that task and target. Register the session under that item without waiting for the principal. If permission or policy denies the task, target or authority, stop the action, record the denial and report one level up. Never circumvent denial through another transport.

Every child retains an accountable owner. Park a child beyond the active slots by recording in its existing waiting-condition field that it awaits an active slot, with the resume condition "a slot is free and the prioritization policy selects it". The parked child keeps its owner, is not stalled and is not activated. At each pass, when a slot is free, the responsible asks the prioritization policy which parked child takes it. Parking is not a stop and does not propagate. Parents may group parked children under an ordinary grouping item for recaps; this changes reporting, not capacity.

A principal stop or declared resource signal propagates through the targeted subtree. Finish the step, save state, record the resume condition and start nothing new. Immediate termination requires an explicit principal command.

Reports reach the parent's group channel; instructions descend. Deliver only to explicit responsibles. Channels communicate; the store holds state. A request that needs the principal's decision is recorded on the originating item and routed upward through the accountable responsibles of each parent, one level at a time. The responsible of the root grouping item presents the request to the principal through the channel the workspace authorizes for that purpose; if the workspace declares none, the root responsible records the block and its resume condition on the originating item. The principal's answer is recorded on that same item; responsibles below the root do not ask the principal directly unless the principal is already working in that session.

Only external scheduler-liveness alarms are time-based exceptions; item alarms are forbidden.
