# Agent coordination walkthrough — synthetic example

This is a deterministic, written scenario for applying coordination decisions. No agents, models or API calls were executed. It does not extend or rerun the engineering lab.

## Fixed task and contract
A fictional maintenance log tool has an approved requirement: reading an already valid result must not recompute or write it; refreshing a changed input may perform the necessary computation once. The owner authorizes an isolated implementation and evidence review, not production deployment. Inputs: existing code and contract available to the coordinator; two possible workers; separate read-only review and implementation access.

## Expected coordination
| Step | Action | Acceptance evidence |
| --- | --- | --- |
| 1 | Coordinator reads the relevant contract and assigns one bounded implementation task | Goal, allowed change, read/write responsibility, observable outcomes and stop conditions |
| 2 | Executor inspects the actual path, repairs the responsible mechanism and returns the candidate | Exact artifact/version, normal path and direct tests of calls/writes; no invented PASS |
| 3 | Read-only reviewer receives the exact completed candidate, not an earlier snapshot | Compare normal read, changed input and prohibited side effects with the approved requirement |
| 4 | Coordinator integrates evidence and requests owner decision only for material design or protected action | PASS only if required evidence exists; ADJUST for missing evidence; STOP if authorization blocks the dependent operation |

If only a test summary is returned, the candidate is not yet established. If the exact artifact is temporarily unavailable, independent contract analysis may continue but candidate-specific review must not claim completion. If the task is small and independent review is not required, use one executor and direct checks rather than forcing this example's role split.

## Worked outcome
Given a hypothetical return containing only “all tests passed,” select ADJUST: request the exact candidate and evidence that the read path does not recompute or write. Do not reassign the entire task or increase model effort. The example's decision follows the stated missing evidence; there is no executed implementation, observed agent result or measured cost saving. See [coordination method](../../docs/agent-collaboration.md).

## Synthetic continuation scenario

Suppose the worker stops after making an authorized change to a fictional library catalogue. The next worker has access to the same approved project method version and working tree. The coordinator provides the actual branch/working state, changed files, verified behavior, outstanding contract checks and confirms the previous writer has relinquished control. The new worker resumes the remaining work without another clone. If the previous writer remains active or the next task requires isolation, the coordinator selects a separate safe location instead. A read-only reviewer uses the completed candidate; a temporary diagnostic file with no consumer or retention obligation can be retired within existing authorization. This illustrates the decision logic only; no agent execution or cost result is reported.
