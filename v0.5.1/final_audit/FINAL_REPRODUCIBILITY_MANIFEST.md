# Paper reproducibility manifest

Source commit `0b714f8896982126c4111d2899bea1b04bdfb003` on closure `eaa95cb`. The seven paths below define the release. An independent nonlocal Git clone checked out only these files with clean status. All seven matched the source commit byte for byte with Git line-ending conversion disabled. The quadratic action is the analytic input. Both runners embed their parameters and require no external data.

## Release files

| Repository path | Bytes | SHA-256 |
|---|---:|---|
| v0.5.1/closure/canonical_audit.py | 4890 | 515b3df6345673cf0f4cf819555735ed3bdde40d20995a72f545582d354881e1 |
| v0.5.1/closure/mode_scan.py | 6801 | 64e9ce2c6a572988b793a756851dbaabfcae4ecada17ed9d98aea611c13ba93b |
| v0.5.1/experiments/run_v051_checks.py | 555 | cab47df68e9abca9547209fe28877aee126d969783493b5b9ca302e69475bc72 |
| v0.5.1/final_audit/audit_reproduction.py | 12824 | 2ddd75e327d343c925392333655ec882445ffdc1cc1d3d2ac31438d913072fa8 |
| v0.5.1/report/complete_quadratic_scalar_action.md | 3583 | 8a0762b2ad7bef9051b4d765544e02e4dd276cebb611163bab584f1354ebe58a |
| v0.5.1/src/constraint_checks.py | 9744 | 22f18a979325741f7981e0d4b7bc62321f09780ad2f2aabdf789dad184cf554e |
| v0.5.1/tests/test_constraint_checks.py | 1240 | a020ad3d199102d1b154e9109a939b5e95a3234795ab214b44dd68aa93f9129c |

## Fresh outputs

| Repository path | Bytes | SHA-256 |
|---|---:|---|
| v0.5.1/closure/05_mode_spectrum.csv | 705333 | 8507034df1e84d5b637136cae4521353d1a161e95172e44abd58d2d198b9c0fc |
| v0.5.1/closure/09_baseline_comparison.csv | 60987 | ddb407f56c1a6a7275ddf7761038a572e49044b9cc5a9a1c369ece85141be2ac |
| v0.5.1/results/symbolic_constraint_checks.json | 3623 | bc2a06932845db868f90a7f972b185d25380a0ffb89d908fba97697910eb104f |

Both commands exited 0 under Agg. The scan wrote exactly two CSVs with 4,860 rows (810 sets) and 540 comparison rows, excluding headers. The v0.5.1 check runner wrote one JSON with generic rank 4 and exceptional l=1 rank 2. All three raw hashes matched the pre-existing Windows files, which were outside the clone. CSV hashes include CRLF. The JSON uses Windows text newlines.

## Repeat in PowerShell from the repository root

Observed Windows environment with Python 3.14.5, NumPy 2.4.6, SymPy 1.14.0 and mpmath 1.3.0. The interpreter used installed packages in isolated mode without a dependency lock.

```powershell
$dest = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
git clone --no-local -n -c core.autocrlf=false . $dest
Set-Location $dest
git sparse-checkout set --no-cone /v0.5.1/src/constraint_checks.py /v0.5.1/tests/test_constraint_checks.py /v0.5.1/experiments/run_v051_checks.py /v0.5.1/report/complete_quadratic_scalar_action.md /v0.5.1/final_audit/audit_reproduction.py /v0.5.1/closure/mode_scan.py /v0.5.1/closure/canonical_audit.py
git checkout --detach 0b714f8896982126c4111d2899bea1b04bdfb003
git status --short
$env:MPLBACKEND = 'Agg'
python -I -B v0.5.1/closure/mode_scan.py
if ($LASTEXITCODE) { throw 'Scan failed' }
python -I -B v0.5.1/experiments/run_v051_checks.py
if ($LASTEXITCODE) { throw 'Checks failed' }
Get-ChildItem v0.5.1 -File -Recurse | Get-FileHash -Algorithm SHA256
```

The sparse checkout omits historical results, including both tracked CSV destinations. The two audit scripts and the test module preserve prior verification. No audit or test suite was repeated.

The historical particle runner remains incomplete. Its twelfth CSV immediately precedes the first plot at `experiments/run_all.py:61`. A single Agg diagnostic using the existing profile rendered that plot to memory (72,083 PNG bytes). The earlier stall could not be reproduced at the rendering step. Disk saving and subsequent stages remain unverified. No root, v0.4 or v0.5 experiment supplies evidence for this paper.
