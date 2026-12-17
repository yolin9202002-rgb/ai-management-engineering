# Engineering Improvement Lab

A synthetic equipment-maintenance register demonstrating a behavioral correction and a change in responsibility design. This is an in-memory example, not a maintenance product. Python 3.11 or later and its standard library are sufficient.

## Run the shared contract

From this directory, on PowerShell:

```powershell
$env:LAB_IMPLEMENTATION = 'baseline'; python -m unittest discover -s tests -v
$env:LAB_IMPLEMENTATION = 'improved'; python -m unittest discover -s tests -v
Remove-Item Env:LAB_IMPLEMENTATION
```

On a POSIX shell:

```sh
LAB_IMPLEMENTATION=baseline python -m unittest discover -s tests -v
LAB_IMPLEMENTATION=improved python -m unittest discover -s tests -v
```

With no environment variable, the suite selects improved. Baseline intentionally exits unsuccessfully: its manual entry rejects a valid catch-up outside the simulated schedule. The same tests and fixtures run against both implementations; no failure is marked as expected or hidden.

## Focused feedback example

When the question is the manual entry’s valid catch-up behavior, execute the existing named test rather than write a new one. From this directory, with the standard-library runner (no pytest dependency):

```sh
LAB_IMPLEMENTATION=improved python -m unittest discover -s tests -k test_T02_manual_outside_window -v
```

PowerShell: `$env:LAB_IMPLEMENTATION = 'improved'; python -m unittest discover -s tests -k test_T02_manual_outside_window -v` (remove the environment variable afterward). Set the implementation to `baseline` to reproduce the known error. Verify the named test actually ran; the focused result does not establish all other behaviors. For the full contract, use the existing commands above. Reuse applicable evidence and expand when a changed shared responsibility requires it. See [Effective Verification](../../skills/effective-verification/SKILL.md). This illustrates native selection, not measured AI efficiency.

## Interface and design

Each module exports `scheduled(events, register, *, in_window)` and `manual(events, register, *, in_window)`. Both return `(new_register, summary)` or raise `ValueError` with a stable error code. `in_window` simulates a scheduling condition; it does not read the clock. The improved implementation accepts both values for both entry points, because scheduled invocation is an input mode and manual catch-up is independent of the schedule. Baseline's manual entry incorrectly rejects `False` before validation.

The baseline separately implements update processing in each entry point while sharing input validation. The improved entry points delegate to a single update function. The correction to manual behavior is distinct from that internal refactoring. See [requirements and decisions](docs/requirements-and-decisions.md) and the [evaluation report](docs/evaluation.md) for precise semantics, observations and limitations.

## Apply the skills

Use the [engineering workflow walkthrough](../../docs/engineering-workflow.md#reproduce-the-lab-walkthrough) to connect system understanding, architecture decisions and effective verification to this example. The walkthrough is a way to apply the skills; the recorded contract results do not evaluate skill effectiveness.

## Evidence validity supplement

The [synthetic Git demonstration](docs/evidence-validity.md) reproduces commit/tree/worktree distinctions in a disposable repository. It does not modify the register implementation or measure AI-method efficacy.
