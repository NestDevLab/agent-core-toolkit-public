# Session-goal contract

## Define the outcome

Whoever opens or resumes a task spanning turns sets a goal with a verifiable
end condition. Read the current request, authoritative work item, and any active
goal first. Preserve an existing goal unless its owner authorizes a change.

Check the goal against every requested outcome. Do not silently narrow the goal
to the easiest subset or treat a milestone as completion of the whole request.
If only a partial goal is authorized, state its exact scope and record every
remaining outcome as open with an owner in the authoritative work item. Obtain
approval when this changes the agreed scope or goal.

The end condition must be reachable within the session. Keep multi-day
observations and external waits in the authoritative work item rather than
making them completion requirements for the active session. Separate verified
completion from a recorded wait; a wait does not satisfy the requested outcome.

If scope or completion criteria are unclear, show the exact proposed goal to the
task owner and wait for approval before setting it. Use only task-authorized
limits supported by the runtime. Never set a token budget without an explicit
user request.

## Activate real goal state

Use the runtime's supported native goal command or API and verify that it
accepted the goal. Examples include `/goal` in Claude Code, or the supported
Agent Mesh `goal` command or app-server `thread/goal/set` API for Codex. Discover
the available interface and its contract before invoking it; these examples do
not establish that a particular deployment exposes them.

A goal written in a plan, pasted message, delegation brief, or handoff is not an
active native goal. When resuming, inspect the existing native goal rather than
assuming a relayed goal has already been set.

If the runtime has no native goal capability, state the condition and any
authorized limit at the start of the work block, record them in the authoritative
work item, and check them each turn. Do not claim native activation in this case.

## Stop conditions and waits

End each goal condition with an explicit approval and waiting clause, such as:

> Or stop and ask the task owner if an action requires approval under the
> governing policy, or a goal change is needed; or the session is waiting for a
> response from the task owner, another session, or an event at a precise time,
> and has recorded the owner and resume condition.

For each wait, record the remaining outcome, responsible owner, and observable
condition for resuming in the authoritative work item. For a timed event,
record the exact time and timezone. Continue independent authorized work while
a dependent step waits. A goal never grants permission to bypass an approval,
permission denial, or stricter repository rule.

## Close before handoff

Compare all requested outcomes with evidence before declaring completion. If a
block ends in a wait, report that state and its owner and resume condition;
leave unfinished outcomes open. Clear or close the native goal through its
supported interface when the work block ends, before writing the handoff file.
Verify that closure succeeded. In the fallback case, record the work block's
final state in the authoritative work item before handoff.
