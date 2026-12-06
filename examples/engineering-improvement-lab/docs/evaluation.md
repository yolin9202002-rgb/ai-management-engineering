# Evaluation report

## Run and snapshot

Re-run on 2026-12-07 with Python 3.12.10 on Windows PowerShell, from the lab directory. Both implementations used the same test and fixture snapshots below. These hashes identify the files in this run and do not establish the contents of earlier runs; they cover the software and input fixture, not this report or the interpreter.

| File | SHA-256 |
| --- | --- |
| `baseline/register.py` | `658a7526e2b2151f2bb328b1e3377617635af81f398a93064a9ba441f83f2602` |
| `improved/register.py` | `b17fe16827215c24cba458baeefd0196d235d2de3e378ab0c71ea886eff41b7a` |
| `tests/test_contract.py` | `53b0c185508f01e09eacae3c14a9951e4eb4264128e9c793c0c5e93364f9bc73` |
| `fixtures/events.json` | `15555ef8fe2d15916e0efeb9481de417ffaad11629741fcbe8b2e1a84cce5821` |

Commands:

```powershell
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:LAB_IMPLEMENTATION = 'baseline'; python -m unittest discover -s tests -v
$env:LAB_IMPLEMENTATION = 'improved'; python -m unittest discover -s tests -v
```

## Observed results

| Shared test | Baseline | Improved |
| --- | --- | --- |
| T01 scheduled valid | pass | pass |
| T02 manual outside window | **error** | pass |
| T03 identical repeat | pass | pass |
| T04 conflicting ID | pass | pass |
| T05 unknown equipment or invalid date | pass | pass |
| T06 atomic mixed batch | pass | pass |
| T07 empty batch | pass | pass |
| T08 entry equivalence and no mutation | pass | pass |
| Batch conflict is atomic | pass | pass |
| Batch duplicates, order and counts | pass | pass |
| Input unchanged on failure for both entries | pass | pass |
| Invalid batch | pass | pass |
| Invalid event shapes | pass | pass |
| Invalid initial register | pass | pass |
| Result owns mutable objects | pass | pass |

Baseline: 15 tests, 14 passed, one error. Improved: 15 tests, 15 passed. For T02, the expected result was an appended event and `{"added": 1, "duplicates": 0}`; baseline instead raised `ValueError("outside_schedule")`. Improved returned the expected result. The baseline run ended `FAILED (errors=1)`; improved ended `OK`. No reviewer acceptance beyond this reported execution is implied.

These deterministic cases show the tested behavior on the identified snapshots, not all possible inputs, concurrency, persistence, or real-world use. They do not evaluate the effectiveness of an AI-assisted work method. No runtime or general maintainability claim is made; a fair method comparison would require the separate repeated-trial protocol in the project evaluation specification.
