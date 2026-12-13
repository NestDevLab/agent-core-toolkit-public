# Coordination pass

Only standing responsibles of grouping items apply this pass. Finite-goal coordinators gain no persistent-monitoring authority.

The workspace's authoritative work-item store holds all work. Parents group items without fixed levels. Each grouping item has one or two explicit responsibles and an active-child limit. Reuse existing store fields for owner, next-action, waiting-condition and log, and the registry's existing role record. Add no registries or status fields.

A following session is the session currently recorded in the workspace's session registry as responsible for the item. A group channel is whatever shared conversation the workspace provides for an item's responsibles and its children's responsibles. Where either facility is missing, record the same information on the item and report the gap without inventing that facility.

Every responsible of a grouping item owes one pass whenever its own trigger fires. Read children's states from the store, not transcripts. First exclude terminal children: done, cancelled or archived. Then keep explicitly paused children paused; never wake them. Classify the remaining children by state, never elapsed time:

- **Moving:** an owner works under an active goal ending at the objective's real completion.
- **Legitimately waiting:** the item names a dependency, an owner and a resume condition.
- **Stalled:** an agent could act but nobody does, or a non-terminal, unpaused child lacks a goal. Waiting without a named dependency and resume condition, or waiting on the principal for agent-doable work, is stalled.

During its pass, the parent checks that each remaining child grouping item carries a dated confirmation newer than the parent's previous pass. A missing confirmation means a missed pass; treat that child as stalled. Transport acceptance of a message is not a pass confirmation. Address every stalled child during this pass, report one level up, and end the pass by writing a dated confirmation on the grouping item in the store. Use no hour thresholds or escalation chains.

Coordinators delegate unless the principal requests execution or the work is trivial. Configure delegation once: reuse a live session on the item, otherwise prefer a same-runtime child. If capability or availability prevents the preferred transport starting a child this turn, use another supported transport already authorized for the same task and target, register the session under that item without waiting for the principal. If permission or policy denies the task, target or authority itself, stop that action, record the denial and report one level up. Never change transport to circumvent that denial.

Every child retains an accountable owner. Park children beyond active capacity with written reasons. Parents may group parked children under one ordinary grouping item for a recap; grouping changes reporting, not active capacity. Workspace prioritization policy orders active slots.

A principal stop or declared resource signal propagates through the targeted subtree. Finish the step, save state, record the resume condition and start nothing new. Immediate termination requires an explicit principal command.

Reports reach the parent's group channel; instructions descend. Deliver only to explicit responsibles. Channels communicate; the store holds state. Principal decisions belong to items and climb one level at a time; ask directly only when the principal already works in that session.

Only external scheduler-liveness alarms are time-based exceptions; item alarms are forbidden.
