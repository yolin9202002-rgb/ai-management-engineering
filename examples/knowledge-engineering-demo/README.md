# Knowledge engineering walkthrough — synthetic example

All records, people (roles only) and equipment below are invented for illustration. This is a worked paper example, not a live interview, measured experiment or real customer case.

## Fixed inputs
- S-01, observation log v1: at 09:00 a carton label station produced two faint labels on a test roll; the operator stopped the station and noted that print settings had not changed.
- S-02, maintenance note v1: a technician cleaned a visible residue from the print head; a single test label was legible at 09:20. No durability trial was recorded.
- S-03, simulated expert account v1: the technician considered residue and ribbon tension as alternatives, inspected the head first, and had the operator approve the test restart. The account alone does not independently verify tension or approval.

## Walkthrough and expected output
1. Elicit: ask what cues were observed, what alternatives were considered, who acted and approved, and what remained untested. Do not lead with a cause.
2. Reconstruct: the objective was legible labels; stop → inspection and cleaning → single test. Separate observed records from expert recollection.
3. Ground claims:

| ID | Claim | Link | Status |
| --- | --- | --- | --- |
| C-01 | Two test labels were faint and the station was stopped | S-01 supports | supported within synthetic record |
| C-02 | Residue was observed and cleaned; one subsequent label was legible | S-02 supports | observed sequence, not root-cause proof |
| C-03 | Ribbon tension was considered | S-03 supports | simulated recollection; tension not measured |
| C-04 | Cleaning permanently resolved the fault | S-02 limits | unsupported: no durability test |
| C-05 | Operator approved test restart | S-03 supports | recollection only; approval record absent |

4. Model M-01: know-what (faint output and observed residue), know-how (inspect and use authorized maintenance procedure), know-why (residue as a possible explanation, not confirmed cause), know-when (similar symptoms within the approved equipment procedure), judgment (consider alternatives, distinguish observed improvement from causal proof), experience (one successful test is insufficient for a durability claim).
5. View V-01: “A maintenance intervention was followed by one legible label. A causal or lasting fix remains unverified.” Link to C-02/C-04; retain full source record for authorized readers.
6. Revision R-01: revise the overclaim C-04 from “permanent fix” to “not established”; preserve previous claim and reason. A real domain owner would need to confirm before use.

## Acceptance criteria and example result
The worked output includes all six record types, explicit claim-to-source relationships, a rejected overclaim, separate role attribution and a limited summary. C-04 must not be accepted, and C-05 must not be treated as a documented approval. The example demonstrates the expected representation; no independent reader, real domain expert or actual transfer test has been performed. It is not an equipment service instruction. See [method](../../docs/knowledge-engineering.md) and [record template](../../templates/knowledge-record.md).
