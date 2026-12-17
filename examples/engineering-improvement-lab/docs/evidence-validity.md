# Evidence validity — synthetic Git demonstration

This small mechanism demonstration uses a temporary, independent repository with fictional data. It does not use the surrounding repository, network, product data, personal settings or agent traces. Git and Python 3.11+ are required. Run the following Python code in an authorized disposable environment; temporary files are removed by `TemporaryDirectory`. It configures author identity only in the temporary repository. Do not run the Git operations against a real project.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

with TemporaryDirectory() as tmp:
    root = Path(tmp)
    def git(*args):
        return subprocess.check_output(['git', '-C', str(root), *args], text=True).strip()
    git('init', '-q')
    git('config', 'user.name', 'Synthetic Example')
    git('config', 'user.email', 'example@example.invalid')
    source = root / 'logic.py'
    source.write_text('VALUE = 1\n', encoding='utf-8')
    git('add', 'logic.py')
    git('commit', '-qm', 'A: baseline')
    a = git('rev-parse', 'HEAD')
    tree_a = git('rev-parse', 'HEAD^{tree}')
    bytes_a = source.read_bytes()
    git('commit', '--allow-empty', '-qm', 'B: empty commit')
    b = git('rev-parse', 'HEAD')
    tree_b = git('rev-parse', 'HEAD^{tree}')
    print('A/B commit differs:', a != b)
    print('A/B committed tree equal:', tree_a == tree_b)
    print('A/B actual source bytes equal:', bytes_a == source.read_bytes())
    source.write_text('VALUE = 2\n', encoding='utf-8')
    (root / 'runtime.conf').write_text('mode=synthetic\n', encoding='utf-8')
    print('Dirty B commit unchanged:', b == git('rev-parse', 'HEAD'))
    print('Dirty B committed tree unchanged:', tree_b == git('rev-parse', 'HEAD^{tree}'))
    print('Dirty B actual source changed:', bytes_a != source.read_bytes())
    print('Dirty B status:', repr(git('status', '--porcelain')))
```

Observed in the local candidate check (2026-12-16):

```text
A/B commit differs: True
A/B committed tree equal: True
A/B actual source bytes equal: True
Dirty B commit unchanged: True
Dirty B committed tree unchanged: True
Dirty B actual source changed: True
Dirty B status: 'M logic.py\n?? runtime.conf'
```

## Interpret the result

| Situation | What is established | What is not established |
| --- | --- | --- |
| A → B (empty commit) | Commit identity changes while committed tree and observed source bytes remain equal. | Equality of all external dependencies, test conditions or formal approvals. |
| Dirty B | HEAD and committed tree remain unchanged while actual source and untracked configuration change. | Whether every old test is invalid or which behavior actually changed. |

Check the subject, contract, scope and conditions of each material claim. If relevant changes cannot affect the proven behavior and required approval remains applicable, reuse the evidence. If a changed dependency, behavior or contract matters, obtain targeted new evidence. These are method illustrations, not experimental measurements of regression selection or AI performance. Formal approvals and independence follow the actual project contract; a Git comparison does not confer authorization.

See [Review](../../../skills/review/SKILL.md), [Effective Verification](../../../skills/effective-verification/SKILL.md), [Artifact Lifecycle Management](../../../skills/development-artifact-lifecycle-management/SKILL.md) and [evaluation protocol](../../../docs/evaluation-protocol.md#evidence-validity-at-delivery). The existing register lab separately demonstrates software behavior, not method efficacy.
