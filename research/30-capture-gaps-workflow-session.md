# Capture gaps in a workflow session

October 1, 2026. Findings from one Claude Code session (`1e116645`) that ran about 215 workflow subagents across five workflows, plus the changes they suggest. Nothing here is implemented.

## Summary

About 1% of what the session produced reached the store, and the main cause is a stuck flush, not a design limit. One push exceeded the reflection request cap at 01:16Z, and every later push for the session failed with it: 13 of 14 Stop pushes and 120 of 218 SubagentStop pushes. Each failure exited 0, so nothing surfaced it for about four hours. Three smaller gaps decide what survives even when flushing works.

## What reached the store

- Three reflection calls the main model made itself, about 15 observations.
- Ten subagent final messages through SubagentStop, each cut at 4,000 characters.
- One reflection a subagent made itself, five observations.
- One flushed window of main-loop turns and tool results, from the session's only successful Stop at 00:44Z.

What did not reach it:
- Main-loop turns after 00:44Z.
- The final returns of about 205 subagents.
- The 445 Fireflies transcripts the subagents read.
- 1,360 buffered Slack, Linear and Notion tool results.

## Findings

### 1. The flush gets stuck once the buffer passes the request cap

`push` sends every buffered tool execution in one reflection call ([events.ts](../../aion-local/packages/cli/src/hook/events.ts) L200). The reflection request caps `tool_executions` at 64 items and the request at 524,288 serialized bytes. When the call throws, `advance` never runs, so the cursor and the buffer stay where they are and the next push is larger. The hook runner catches the error and exits 0 ([run.ts](../../aion-local/packages/cli/src/hook/run.ts) L161-L167).

State at the time of writing:
- `~/.aion/hook-state/1e116645-….json` holds 1,360 buffered tools.
- `lastFlushAt` is 00:44:52Z.
- The transcript cursor sits at byte 1,151,749 of 3,137,849.
- Every push since 01:16Z logs `reflection request exceeds 524288 serialized bytes` and `expected array to have <=64 items → at tool_executions` in `hook-state/hooks.log`.

A workflow session fills the buffer fast. PostToolUse fired 1,378 times for this session, and most of those fires came from subagents. Subagent tool results land in the parent session's state.

### 2. Structured subagent returns are never captured

SubagentStop pushes the payload's `last_assistant_message` ([events.ts](../../aion-local/packages/cli/src/hook/events.ts) L270). A workflow agent with a schema ends on a StructuredOutput tool call instead of text, so the field is missing and the hook falls back to `pushTurn` against the parent's state. That fallback produced the 120 SubagentStop failures.

All ten captured subagent messages came from agents that returned plain text. None of the roughly 205 schema-returning agents was captured. This is inferred from that exact match; the payloads themselves were not logged.

### 3. Observations and tool results are cut without a mark

`reflectionObservationArgs` cuts a synthesis to `OBSERVATION_LIMIT = 4000` characters ([payload.ts](../../aion-local/packages/cli/src/hook/payload.ts) L17, L204, L219). Tool output is cut the same way at `TOOL_OUTPUT_LIMIT = 2000` (L11). The stored part reports `part_complete: true` and ends mid-word ("Deliver the corrective fe"). A reader cannot tell a short record from a cut one, which weakens the exact-evidence contract.

### 4. The PostToolUse matcher leaves out Fireflies

The installed matcher in `~/.claude/settings.json` is `mcp__slack__.*|mcp__linear-mcp-server__.*|mcp__Notion__.*`. Fireflies transcripts were the session's largest primary source, and they never enter the buffer. No recorded decision explains the exclusion.

## Suggestions

1. **Flush in bounded batches.** Split buffered executions and turns into requests under both caps. Advance the cursor after each accepted batch. If a single item cannot fit, record a skip marker for it and move on. Keeps the record honest without adding a gate.
2. **Make a stuck flush visible.** When a push fails, write the failure where the next recall pack or `aion doctor` will show it, for example "capture failing for this session since 01:16Z". The four silent hours did more damage than the cap.
3. **Keep subagent tool results out of the parent buffer.** Flush them on the subagent's own stop instead.
4. **Capture structured returns.** When `last_assistant_message` is missing, read the final StructuredOutput input from the subagent's own transcript, if the payload carries its path. Do not fall back to the parent's turn path.
5. **Store whole, bound the reader.** Keep the full synthesis and tool output in the source record. Apply length bounds only to what generation reads, the way the capture-class floor already treats short captures ([capture-class.ts](../../aion-local/packages/core/src/reflection/domain/capture-class.ts)). If a cap stays, append a visible truncation marker with the original length.
6. **Decide on Fireflies in the matcher**, and record the reason either way.

## Recovery for this session

The cursor never moved past 00:44Z, so the main-loop turns are still readable from the transcript. `sessionEnd` drops hook state only after a successful push (events.ts L287), so a failed push at session end should leave the cursor in place. Confirm that before relying on a replay after batching ships.

The schema subagents' returns survive in each workflow's `journal.jsonl` under the session's `subagents/workflows/` directory. The research they produced is on disk in a separate local research directory outside this repo.

A separate, optional step is to push the distilled layer as bulk observations: the theme catalog, the intangibles read, and the promotion evidence. That comes to about a hundred observations. Whether to do it is Ryan's call.
