---
name: session-close
description: Close one identified session through scoped cleanup and verified archival. Invoke manually.
license: MIT
metadata:
  author: NestDevLab
  version: "1.1"
---

# Session close

An explicit invocation authorizes ordinary cleanup and native archival of the invoking session or one explicitly named target, subject to both dependencies' safeguards. Plan-only requests stop before any cleanup or archival. Never infer authority from a completed task.

1. Resolve the exact session once. Load [session-clean](../session-clean/SKILL.md) and [session-archive](../session-archive/SKILL.md). Stop if either is unavailable or target identity is uncertain. Check open work, owner transfers and archive cascade effects. Before any removal, complete every required handoff, verify its receipt and confirm which inputs have been released for cleanup. If a required handoff is pending or uncertain, stop before cleanup.
2. Run session-clean for that target. Preserve anything needed for the durable note, recovery or a handoff. Carry its verified result and retained paths into the archive note. Stop if the user made a blocked cleanup item a condition of closing. Otherwise explicit retention with a reason and owner can close the cleanup stage.
3. Recheck handoffs and their receipts. Stop before archival if any required handoff is pending or uncertain. Run session-archive for the same target. Verify the private durable note before requesting native archival. Report cleanup, the note path and archive status separately. If archival fails or ends the turn, follow session-archive's reporting and retry rules. On retry reconcile verified stages and reuse their evidence.
